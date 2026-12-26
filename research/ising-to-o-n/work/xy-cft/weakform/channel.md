# 在大质量频率上读出整锥的标准部分

**研究推导，待复核。** 取[反向支撑](reverse.md)和[解析插值](poisson.md)的 W、$s,B_\infty,\eta,\rho,u$。本页保留模偏移的有限谱轴，允许 $\eta(1)<1$ 及 $\int|\lambda|d\eta=\infty$。用 $\mathcal V$ 表正半径对数坐标的角重数。一次磁输入用 $J$ 作半径嵌入，$P_+$ 为实际正半径投影。

## 结论

对 $f\in L^2(d\eta)$，取从一次到标准部分的嵌入 $f(B_\infty)s J$，先按谱截断，再由[联合谱的标量压缩](../atlas/spectrum.md#两个切面的归一)延拓。它交织伸缩。于是
$$
       \widehat{P_+ f(B_\infty)s J h}(\tau)
                          = U(\tau) f\ \widehat h(\tau)
$$
在对数半径的 Fourier 坐标成立，几乎每个 $\tau$ 上 $U(\tau):L^2(d\eta)\to\mathcal V$ 为收缩。事实上对可数稠密参数共同取代表，算子范数界来自所嵌入向量的总范数。

存在收缩 $W_Y:L^2(d\rho)\to\mathcal V$，$Y>0$，使
$$
 \boxed{\begin{gathered}
     \|W_Y e^{-i\theta\lambda}-u(iY e^\theta)\|\longrightarrow0
                                           \qquad(\theta\in\mathbb R),\\
     \|W_Y h\|\longrightarrow \|h\|_{L^2(d\rho)}
                                           \qquad(h\in L^2(d\rho)),\\
  \int_a^b \big\|U(-Yt) f-
          W_Y\big(e^{\pi\lambda/2}t^{-i\lambda} f\big)\big\|^2\,dt
                                      \longrightarrow0
                   \qquad(0<a<b<\infty,\ f\in L^2(d\eta)).
 \end{gathered}}                                                      \tag{1}
$$
极限均为 $Y\to\infty$。第三行取质量频率的负侧；正侧由 $j_0$ 共轭给相应的未来标准部分。若 $s$ 在一次空间占满，$f=1$ 给的就是 $u(-Yt)$。一般情形不把两者混用。每个固定 $f$ 在这些频档上的零半径漏失平均趋零。

还可取任一固定连续实形状函数 $F$，令 $\rho(d\sigma,d\lambda)$ 及 $\eta(d\sigma,d\lambda)$ 为[贴边形状与模偏移的联合律](../atlas/spectrum.md#结论)，省略形状时仍表示其边际。则
$$
 \begin{aligned}
    \lim_{Y\to\infty}\langle W_Y h,F(\sigma) W_Y k\rangle
         &=\int F(\sigma)\overline{h(\lambda)}\,k(\lambda)
                                              d\rho(\sigma,\lambda),\\
    \langle U(-Yt)f,F(\sigma) U(-Yt)g\rangle
         &\longrightarrow \int F(\sigma)\overline{f(\lambda)}\,g(\lambda)
                                              d\eta(\sigma,\lambda)
                               \quad\text{于 }L^1([a,b],dt).
 \end{aligned}                                                       \tag{2}
$$
这里 $h,k\in L^2(d\rho)$，$f,g\in L^2(d\eta)$。没有断言 $W_Y$ 本身强收敛。

## 平衡的外函数

取[下半平面的外函数](poisson.md#插入下半平面的标量外函数) $m_{\lambda,Y}(z)$，同一边界模平方 $w(x,\lambda)$，但把相位常数选成 $m_{\lambda,Y}(-iY)>0$。则
$$
        m_{\lambda,Y}(Yz)\longrightarrow (iz)^{i\lambda}
                                          \qquad(\Im z\le0,\ z\ne0)
                                                                    \tag{3}
$$
在紧 $\lambda$ 段及所示区域的紧集一致，幂取右半平面支。事实上 $\frac12\log w(Yx,\lambda)$ 在 $x\ne0$ 趋于 $-\frac\pi2\lambda\,\mathrm{sgn}(x)$，且有一致上、下界。在内点，Poisson 积分和调和共轭的收敛来自支配收敛，对共轭核在 $-i$ 减去常数，远端即有平方衰减。对实边紧段离开零，边界值和一次导数都一致趋于相应常数及零，近对角主值可先减去同点值，其余仍为支配收敛。极限的实部和在 $-i$ 的相位恰由 $i\lambda\log(iz)$ 实现。

沿用该文的下半平面反向乘子 $v_h(z)$，定义
$$
         F_Y(z)h=v_{m_{\lambda,Y}(Yz)h(\lambda)}(Yz),\qquad
                    W_Y=F_Y(-i).
$$
先对紧支参数用 (6) 的加权估计，再按稠密性得到定义在 $L^2(d\rho)$ 上的算子值全纯收缩。由[压缩恒等式 (5)](poisson.md#插入下半平面的标量外函数)，
$$
          \langle u(Y\bar z),F_Y(z) h\rangle
                             =\int m_{\lambda,Y}(Yz)h(\lambda)d\rho .
                                                                    \tag{4}
$$
对非紧支参数仍成立，因为左端范数至多为 $\|h\|_{L^2(d\rho)}$，从紧支参数即有 $m_{\lambda,Y}(Yz)$ 的 $L^2(d\rho)$ 范数至多一。

## 内点取等传到整个频档

固定 $h_\theta(\lambda)=e^{-i\theta\lambda}$，取 $z_\theta=-i e^\theta$。在 (4) 的右端，先截断紧 $\lambda$ 段，用 (3)，再以上述 $L^2$ 界放开，得到极限 $\rho(1)$。另一方面，
$$
      \|u(iYe^\theta)\|^2\to\rho(1),\qquad
                      \|F_Y(z) h_\theta\|^2\le\rho(1)
$$
由[贴边联合律](../atlas/spectrum.md#结论)和收缩性成立。故
$$
       \int_{\mathbb R} P_{e^\theta}(t)
              \|F_Y(t)h_\theta-u(iYe^\theta)\|^2dt\to0 .            \tag{5}
$$
确实展开平方，交叉项的积分由 Poisson 公式即为 (4) 的实部。边值可先对可数稠密输入共同取，再按收缩性延拓。用 $P_1\le C_\theta P_{e^\theta}$，由 (5) 及 Poisson 公式得 (1) 第一行。第一行在有限指数和上取内积，仍用贴边联合律，便得 (2) 第一行及 (1) 第二行。再由指数张成稠密和收缩性延拓。

对任何 $h\in L^2(d\rho)$，(5) 也给
$$
                  \int_a^b\|F_Y(-t)h-W_Yh\|^2dt\to0                \tag{6}
$$
先取指数和再逼近。对于值在 $L^2(d\rho)$ 的连续函数 $t\mapsto h_t$，同样成立，以在有限个子段内取常值的函数一致逼近即可。

## 回到实际重数

在 $t\in[a,b]$，反向支撑公式中的 $a(-Yt)$ 趋一而 $b(-Yt)$ 趋零，误差一致指数小。对紧支的参数 $h$，由 (3) 和[正负两套嵌入 (4)](poisson.md#整锥模共轭磁腿的谱权)，
$$
      F_Y(-t)h
         = U(-Yt)\big(e^{-\pi\lambda/2} t^{i\lambda}h(\lambda)\big)
                                   +o(1)
$$
在该段本质一致。因为正侧 $T_+$ 的输入为 $e^{-\pi\lambda}m_{\lambda,Y}(-Yt)h$，而 $( -it)^{i\lambda}=e^{\pi\lambda/2}t^{i\lambda}$。右端的参数变换从 $L^2(d\rho)$ 到 $L^2(d\eta)$ 等距。两边均为收缩，故上述比较的 $L^2([a,b])$ 版本对全部参数成立，也对连续变化的 $h_t$ 成立。以 $h_t=e^{\pi\lambda/2}t^{-i\lambda} f$ 代 (6)，得到 (1) 第三行。

由收缩性及 (1) 第二行，随 $t$ 变化的这些紧参数族也有范数收敛。由完整嵌入的等距性，正半径以外的漏失就是 $\|f\|_{L^2(d\eta)}^2-\|U(-Yt)f\|^2$，所以它的积分趋零。最后将 (1) 第三行代入 (2) 第一行，对两槽的连续参数取极限，公共的 $t^{-i\lambda}$ 相位抵消，$e^{\pi\lambda}d\rho=d\eta$，即得 (2) 第二行。

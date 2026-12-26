# 反向支撑给出解析左逆

**研究推导，待复核。** 取三维自由 XY 在 $\beta_\chi$ 的 [W](../normalization.md)。本页只取外楔交。保留[反向支撑](../weakform/reverse.md)的 $J,T_\theta=A_\theta+i C_\theta,\mathcal L$，令
$$
        V_\theta=A_\theta+C_\theta\mathcal L,\qquad
        h=\eta(1)\le1,\qquad r_\theta=\int e^{i\theta\lambda}d\rho,
        \qquad r=r_0=\rho(1).
$$
$\eta,\rho$ 为[贴边联合律](../atlas/spectrum.md#结论)，故 $r_\theta$ 实，$0\le r\le h$，且 $r>0$ 恰当 $h>0$。在 $\log R$ 的正半径表示中，$J$ 的上半平面乘子为 $\mathfrak u$，$V_\theta$ 的下半平面乘子为 $v_\theta$。$J$ 保留零半径分量，$V_\theta$ 没有该分量。

## 结论

有
$$
 \boxed{\qquad
        V_\theta^*J=r_\theta 1,\qquad
        \langle v_\theta(\bar z),\mathfrak u(z)\rangle=r_\theta
                                                    \quad(\Im z>0).
       \qquad}                                                      \tag{1}
$$
于是若 $h>0$，$\mathfrak u$ 有有界全纯左逆，且令
$$
              C_*=\frac1{\sin(\pi d/2)},\qquad
              a=\frac{r^2}{r^2+C_*^2(h-r^2)},\quad d=\Delta-1/2 ,
$$
有以下三个比较。
$$
 \boxed{\begin{aligned}
       1-\|\mathfrak u(z)\|^2
               &\le1-a\le 2C_*^2(1-r) \qquad(\Im z>0),\\
       a\,\mathbf1_{R_1>L}&\le J^*\mathbf1_{R>L}J
                            \le\mathbf1_{R_1>L}\qquad(L\ge0),\\
       a\,1&\le B_x^*B_x\le1\qquad(x\ge0),\qquad B_x=e^{xQ}Je^{-xQ_1}.
 \end{aligned}}                                                      \tag{2}
$$
第一式也对几乎每个实边成立。第二式按尾积分给任一非负递增函数的相同两侧比较，故任意高阶正矩也不改变常数。第三式尤其包括随 $x$ 变化的输入。若 $h=0$ 可取 $a=0$，此时未取得左逆。注意 (2) 第一个上界由外整锥缺失控制，不要求内部和外部的整锥相同，也不要求 $h=1$。

## 一次标量积

按[整锥模共轭 (5)](terminal.md#物理模共轭的同一系数)，
$$
          j\iota=e^{-\pi B_\infty}s\iota j_1 .
$$
这里 $j,j_1$ 是外整过去锥和一次过去锥的模共轭，$s$ 为外标准投影，$B_\infty$ 为整锥模偏移。由[一次锥的几何作用](../modular/cone.md#未来锥的一次空间)的过去版本，$j_1$ 与一次右楔共轭的乘积在 $(p,k,m)$ 上为 $e^{-i\pi\Delta}$ 乘 $k$ 反射。具体地，右楔反射将 $(u,v,y)$ 送到 $(-u,-v,y)$，再用过去锥的共轭得到 $e^{-i\pi\Delta}$ 乘 $(u,v,-y)$。先对未来锥内实窗，再由复线性和稠密性得到该式。故按[反向嵌入 (1)](../weakform/reverse.md#结论)去掉这份公共相位和反射，$T_\theta$ 恰为
$e^{(i\theta-\pi)B_\infty}s\iota$
的质量部分复合一次 Hankel 对合。由偏移测度的压缩及详细平衡，
$$
       T_\theta^*T_\theta=h\,1,\qquad
       T_\theta^*J=\left(\int e^{-i\theta\lambda}d\rho\right)1
                                            =r_\theta 1 .
$$
$J$ 保持实结构，后一常数为实，将 $T_\theta$ 换成 $\bar T_\theta$ 后两式不变。因此 $A_\theta^*J=r_\theta 1,\ C_\theta^*J=0$，得到 (1) 第一式。反向支撑给 $V_\theta$ 在零半径没有分量，故实边几乎处处有
$\langle v_\theta(t),\mathfrak u(t)\rangle=r_\theta$。取内积第二槽线性，$\langle v_\theta(\bar z),\mathfrak u(z)\rangle$ 是上半平面有界全纯函数，边值唯一性给 (1) 第二式。

## 反向算子的范数

记 $k(t)=\cot(\pi(-d+it)/2)$ 为[半轴 Hilbert 变换的乘子](../weakform/reverse.md#对数半径表示)，置 $p_\pm=(1\pm i k)/2$。按输入的对数频率，
$$
          V_\theta=T_\theta p_-(P)+\bar T_\theta p_+(P),
                                  \qquad P=-i\partial_{\log r}.
$$
有
$$
        (|p_-(t)|+|p_+(t)|)^2
           =\frac{1+\cosh(\pi t)}{\cosh(\pi t)-\cos(\pi d)}
             \le C_*^2 .                                            \tag{3}
$$
由上节，$T_\theta-r_\theta J$ 和 $\bar T_\theta-r_\theta J$ 分别是等距乘 $\sqrt{h-r_\theta^2}$，且都与 $J$ 的像正交。二者交织对数伸缩，所以在其谱分解中逐频率有同样的范数界。也可先用 $T_\theta,\bar T_\theta,J$ 的两两乘积均与输入伸缩强交换，将每个乘积写成标量乘子，逐频率对三者的 Gram 矩阵使用三角不等式。于是
$$
 \begin{aligned}
    \|v_\theta(t)\|^2
       &\le r_\theta^2+
                   (h-r_\theta^2)(|p_-(t)|+|p_+(t)|)^2,\\
    \|V_\theta\|^2&\le r_\theta^2+C_*^2(h-r_\theta^2).
 \end{aligned}                                                       \tag{4}
$$
特别 $\theta=0$ 时，$z\mapsto v_0(\bar z)^*/r$ 为上述左逆，范数至多为 $a^{-1/2}$。由 $h\ge r$ 及 $h-r^2\le h(1-h)+h^2-r^2$，也可直接按 $h\le1$ 在 $a$ 中取 $h=1$，得到 $1-a\le C_*^2(1-r^2)$。这证明 (2) 第一式。

由[反向支撑 (2)](../weakform/reverse.md#结论)，
$$
        r\mathbf1_{R_1>L}=
               \mathbf1_{R_1>L} V_0^*\mathbf1_{R>L}J .
$$
用 (4) 得 (2) 第二式的下界，上界正是[一次谱序](../atlas/causal.md#三种半径)。把 $e^{2x R^2}$ 的谱读数写成从零开始的尾积分加常数项，代入 $e^{-xQ_1}f$，应用第二式，即得第三式。

## 平均界和适用边界

(4) 第一式在实轴高频有更小的误差。对上半平面的 $z$ 用 Poisson 平均及 (3)，可得
$$
      \|v_0(\bar z)\|^2
         \le h+C_d(h-r^2)\frac{1+\Im z}{1+|z|^2} .
$$
事实上 (3) 比一多出的部分至多为 $C_d e^{-\pi|t|}$，按 $|t|\le|\Re z|/2$ 和余段分割即得所写上盖。结合 (1) 得
$$
    \liminf_{\substack{|z|\to\infty\\\Im z>0}}
                         \|\mathfrak u(z)\|^2\ge r^2/h\qquad(h>0).
$$
这里只用了 $\theta=0$ 的反向算子作估计，没有优化不同 $\theta$ 的组合。$r^2/h$ 可以低于贴边高度的真实极限 $r$。若有一列上半平面内点使 $\|\mathfrak u(z)\|\to0$，则 (1) 迫使 $h=0$，即外整锥的标准部分与一次空间正交。未从 W 排除这种情形。

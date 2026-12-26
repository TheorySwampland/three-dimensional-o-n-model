# 带质量谱锥下的单流阈值权与长时间误差

**条件定理，研究推导待复核。** 在[阈值谱权](weight.md)的相同假设下，真实缩放质量 $\mu\in[0,A]$。对法向和任一切向点流都有
$$
       \boxed{\begin{aligned}
           \sigma_\alpha([2\mu,2\mu+\delta])
                &\ge c\,\exp[-C\delta^{-1}\log(e/\delta)]
                                                    &&(0<\delta\le1),\\
           C_\alpha(u)&\ge c\,\exp[-2\mu u-C\sqrt{u\log(eu)}]
                                                    &&(u\ge1).
       \end{aligned}}                                               \tag{1}
$$
只用临界标准柱曲率有界。改进来自[真实质量谱锥](cone.md)及低角频的加权平均。第一式传回 $Rm\le A$、$[2m,2m+\delta/R]$ 的格点谱乘 $R^4$ 时，仍先固定 $\delta$，格距起点可以依赖 $\delta$。第二式是格距极限中取长时间的结论。

## 交换子两端各自的支撑

保留[缩小带荷片后的外态](weight.md#选取外态)，$s_0=\delta^2$，每枚点流和外态按该页坐标读回，写 $\lambda=\sigma_\parallel([2\mu,2\mu+\delta])^{1/2}$。交换子 $C(t,\mathbf x)$ 一致有界，
$$
 \begin{aligned}
    C(t,\mathbf x)&=0\qquad(|\mathbf x|_\infty>|t|+a\delta^2),\\
    \int C(t,\mathbf x)\,d^2\mathbf x&\ge c_A \delta^{40}.
 \end{aligned}
$$
右侧来自固定片的[低能低动量权](single.md#同时取小动量和小能窗)，与时间无关。第一项截到能量 $\le d=2\mu+\delta$ 的函数 $C_0$ 满足 $\|C_0\|_\infty\le C_A\lambda$，时间频率在 $[2\mu,d]$。其余第一项在 $\omega\ge d$。第二项此时具有更强的支撑
$$
   \omega\le b-\sqrt{\mu^2+k_1^2},\qquad b=\mu+\delta/50 .          \tag{2}
$$
确实左边的向量来自同一份带荷片的伴随作用于真空，荷绝对值一，用[带质量的能量下界](cone.md)。外向量的能量至多 $\mu+\delta/100$，空间动量模至多 $\delta/100$；$\sqrt{\mu^2+k_1^2}$ 对 $k_1$ 为一阶 Lipschitz，故得 (2)。

## 两个截止阶数

取[定量传播](propagate.md)的非负偶 Schwartz 函数 $\eta$，把频域支撑定标至 $[-1/4,1/4]$。记 $\operatorname{sinc}(v)=\sin(v)/v$，设
$$
 \begin{aligned}
         j&=\lceil B\log(e/\delta)\rceil,\qquad
         N=\lceil D j/\delta\rceil,\qquad \epsilon=c_*\delta,\\
         M(v)&=\eta(v)\operatorname{sinc}(v/(16j))^{2j}
                           \operatorname{sinc}(v/(16N))^{4N},\\
         Z(v)&=(\mathbf1_{[-K_0j,K_0j]}* M)(v)\big/\int M .
 \end{aligned}
$$
其中 $K_0$ 大而固定，$c_*$ 足够小，$B,D$ 是稍后选的大常数。两个乘子的 Fourier 支撑在 $[-1,1]$，$\int M$ 在固定正紧区间。$0\le Z\le1$，$|v|\le K_0 j/2$ 时 $1-Z(v)\le C\,4^{-j}$。最后一点由 $|v|\ge K_0 j/2$ 的第一份正弦幂即可。对 $l\le N+2$，
$$
          \int |v|^l(M(v)+Z(v))\,dv\le C j(C N)^l .                \tag{3}
$$
这是第二份正弦幂及宽度 $2K_0j$ 的卷积给出的界。还可用 $|v|^j M(v)\le(16j)^j\eta(v)$，这次只用第一份正弦幂。

置 $D_*(t,x)=\int C(t,x,x_2) Z(\epsilon x_2)\,dx_2$，$D_0$ 同样用 $C_0$。于是 $\|D_*\|_\infty\le C j/\delta$，$\|D_0\|_\infty\le C j\lambda/\delta$。定义实辅助波
$$
    W(\omega,k,z)=\int D_*(t,x)M(\epsilon t)Z(\epsilon x)
          e^{i\omega t-ikx}\cos\!\big(z\sqrt{t^2-x^2}\big)\,dt\,dx .
$$
这里实指自变量，函数值可以是复数。在零处把两个空间乘子都换成一，所得量至少 $c\delta^{39}$。误差在 $|\epsilon t|\le K_0j/4$ 由锥宽及 $1-Z\le C4^{-j}$ 控制，在其余时间由 $M$ 的第一份正弦幂控制。两者合计至多 $C\delta^{-3}4^{-j}$，增大固定的 $K_0$ 即可。于是 $B$ 足够大时
$$
                              |W(0,0,0)|\ge c'\delta^{39} .         \tag{4}
$$

## 固定长度的类时线段

取
$$
    K=64(A+1),\qquad
    a_0=\mu+\delta/8-\sqrt{\mu^2+K^2},\qquad
    s=\mu+\delta/4,\qquad d'=2\mu+3\delta/4 .
$$
从 $(a_0,\pm K,0)$ 连至 $(d',0,0)$。线段的时间差 $d'-a_0>K$，故为类时线。在 $z=0$ 的段上，
$$
       \omega+\sqrt{\mu^2+k^2}\ge\mu+\delta/8,\qquad
                          \omega\le d' .
$$
第一式从下端点开始，因为根式的斜率模不超过一。故取 $c_*$ 足够小，$\epsilon$ 卷积后的轴上数据在整段及一个小邻域只来自 $D_0$。特别所有轴上导数在 $\omega<2\mu-\epsilon$ 处为零。偶法向导数由波方程换回轴导数，奇法向导数为零。对 $f=W$ 或任一原坐标一阶偏导，(3) 给
$$
     |\partial^l f|\le C\delta^{-C_1}\lambda\,
             (C N/\delta)^l\,\mathbf1_{\{\omega\ge2\mu-\epsilon\}}
                      \qquad(l\le N)                               \tag{5}
$$
于两段上，允许任意总阶 $l$。固定幂 $\delta^{-C_1}$ 吸收 $j,N$ 的固定幂。

又 $d'-s>s$ 且 $(s-a_0)^2>K^2+s^2$，后一式直接用 $K>2\mu+1$。故 $\omega=s$ 上 $k^2+z^2\le s^2$ 的整个盘被两段的开双锥覆盖。对任一目标点选择其中一段，作[实 Lorentz 变换](propagate.md#扩维与两根轴线)化为竖轴 $[0,L]$，其中
$$
           L=\sqrt{(d'-a_0)^2-K^2},\qquad
                   \Gamma=(d'-a_0)/L .
$$
目标点的新时间和空间半径为 $T,r$，有 $[T-r,T+r]\subset[0,L]$，$r\Gamma\le C_A$。这次不需长度为 $\delta^{-1}$ 的原线段。

## 低角频的端点权

采用[圆谐平均公式 (4)](propagate.md#低阶圆谐由轴上的导数直接给出)，记 $u_l(T,r)$ 为变换后的 $f$ 在目标圆上的第 $l$ 个系数，$m=|l|$。在该式右侧，轴上时间 $\tau=T+r v$ 对应原时间 $\omega=a_0+\Gamma\tau$。因此 (5) 的非零部分只在
$$
           \Gamma r(1-v)\le \Gamma(L-\tau)
                   =d'-\omega\le 3\delta/4+\epsilon .
$$
$u_l$ 的轴导数乘变换系数至多付 $(C\Gamma)^m$，还有 $r^m/(2^m m!)$。保留权 $(1-v^2)^m$，上述限制给
$$
                       [\Gamma r(1-v^2)]^m\le(C\delta)^m .
$$
这正好消去 (5) 的 $\delta^{-m}$。余下 $(1-v^2)^{-1/2}$ 可积，归一分母至少 $c/\sqrt{m+1}$，只须在 $|v|\le1/(2\sqrt{m+1})$ 积分。故
$$
      \sum_{|l|\le N}|u_l(T,r)|
          \le C\delta^{-C_1}\lambda\sum_{m\le N}
                             \sqrt{m+1}\,(C N)^m/m!
          \le C e^{C N}\lambda .                                 \tag{6}
$$

## 高角频及传播

在[高角频估计 (6)](propagate.md#高角频的统一尾)的证明中，现在 $r\Gamma\le C_A$，于是角度偏移复距 $\zeta\le1$ 只再付 $e^{C_A\zeta(1+|t|)}$。在被积指数上取 Cauchy 圆半径 $j/(j+C_A(1+|t|))$，原实角模仍由锥支撑及 $|z|\le r\le C_A$ 上盖。时间乘子的 $|v|^jM(v)\le(16j)^j\eta(v)$ 遂给
$$
      \sup_\theta|\partial_\theta^j u(T,r\cos\theta,r\sin\theta)|
              \le C\delta^{-C_2}(Cj/\delta)^j.
$$
空间乘子的模不超过一，空间积分长度由锥宽控制。因 $N\ge D j/\delta$，先取 $D$ 大于固定常数，再取 $B$ 足够大，角频大于 $N$ 的总尾不超过 $C\delta^{45}$。求和常数在这两个固定选择后与 $\delta$ 无关。

(6) 及高角频界控制 $\omega=s$ 的圆盘上 $W$ 和它的一阶偏导。由[二维波回传](propagate.md#回到零频率)及 (4)，
$$
                 c'\delta^{39}\le C e^{C N}\lambda+C\delta^{45}.
$$
得 (1) 的法向第一式。切向使用[守恒和空间对称](weight.md#带宽与-ward-读数)，第二式取 $\delta=\sqrt{\log(eu)/u}$ 后用正谱 Laplace 表示。证明中只需一个辅助的空间频率 $k$，另一个空间频率通过紧频测试处理，故未在零动量平面直接取分布限制。

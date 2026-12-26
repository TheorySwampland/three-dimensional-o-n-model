# 余谱的两种首阈值

**研究推导，待复核。** 保留[真流孤立原子](proca.md#结论)的全部参数和假设，取动能归一 $Y$ 的正谱。本页改用质量 $M$ 而非其平方，记
$$
         \rho=Z\delta_{m_J}+\rho_{\rm rem},\qquad
                    \mu=\sqrt{8\kappa},\qquad \tau=1+\mu .
$$
量词仍是先热力学，再连续聚点，最后弱电荷。在本页的论证以前允许将固定的 $d$ 上端再取小。

## 结论

有
$$
      \boxed{\qquad
           \lim_{e\downarrow0}\inf\operatorname{supp}\rho_{\rm rem}
                       =\min(\tau,3).
            \qquad}                                               \tag{1}
$$
若 $\mu\le2$，下界由[单桥消去后的空段](proca.md#结论)得到，上界立即由[二阶谱密度 (2)](../gauge/density.md#定理)得到。事实上在 $\tau$ 刚上方任意固定开区间已有 $\gtrsim e^2$ 权重。以下只须处理 $\mu>2$。在此情形矢量加径向的二阶谱要在更高的 $\tau$ 才出现，但线性真实磁通在三倍矢量质量附近已经有谱。

更确切地，$\mu>2$ 时，对任意 $\eta,\xi>0$，充分小的物理电荷满足
$$
             \rho_{\rm rem}((3-\eta,3+\eta))\ge e^{4+\xi}.          \tag{2}
$$
右边为电荷的幂。这没有预设三粒子散射态或阈值上出现质量原子。

## 第四阶的长时间主项

取[混合配对 (1)](cubic.md#结论)中的切向窗 $f$。时间中心平移到零，写 $f=e_0 u(y)\psi(s)$，$u\ge0$ 为[空间指标乘帐篷](../gauge/branch.md#空间波与时间窗)，$\psi(s)=(1-|s|/d)_+$。令
$$
       b=(1-\Delta)^{-1}\operatorname{curl} f,\qquad
          c=(\mu^2-\Delta)^{-1}|b|^2,\qquad
                    A(s)=\int b_1(y,s)c(y,s)\,d^2y .
$$
这里 $b_1=\partial_s(1-\Delta)^{-1}(u\psi)$。设 $H(s)=\tfrac12 e^{-|s|}$。因 $u$ 的所有 $d\mathbb Z^2$ 平移和恒为一个正数 $u_0$，上端单流作平移和给
$$
                  F_*(r)=12u_0\int(H*\psi)'(s-rd) A(s)\,ds .
$$
事实上另一个非零旋度分量含空间导数，平移和后恰为零。

当 $s\to+\infty$，
$$
                  A(s)=-(c_0+o(1))s^{-2}e^{-3s},
                             \qquad c_0>0 .                       \tag{3}
$$
用核 $e^{-|x|}/(4\pi |x|)$ 及其一阶导数，令 $y=\sqrt s\,z$。逐个固定 $z$，
$$
       s e^{s} b(\sqrt s\,z,s)
              \longrightarrow -a_0 e^{-|z|^2/2}e_1,\qquad
          a_0=(4\pi)^{-1}\int e^t u(y)\psi(t)\,d^2y\,dt>0 .
$$
因 $u\psi$ 有界紧支且核导数局部可积，$|b(x)|\le C e^{-|x|}/(1+|x|)$。$\mu>2$ 时，同样 $|c(x)|\le C e^{-2|x|}/(1+|x|)^2$，由卷积中保留 $(1+|w|)^2 e^{2|w|}$ 积分。故
$$
          s^2 e^{2s} c(\sqrt s\,z,s)
              \longrightarrow a_0^2 e^{-|z|^2}/(\mu^2-4).
$$
最后常数是质量 $\mu$ 的标量核对 $e^{2w_2}$ 的积分，先积掉两维空间即可。两次取极限均可支配，空间积分用
$\sqrt{s^2+s|z|^2}-s\ge c\min(|z|^2,|z|)$（$s\ge1$）。乘回 $d^2y=s\,d^2z$ 得 (3)。

按[同一时间差分](cubic.md#结论)，
$$
          \mathcal D_1 H(t)
                    =-\sinh(d-|t|)\mathbf1_{|t|\le d} .
$$
右边卷积 $\psi$ 后得到紧支、非正且不恒零的函数 $K$。因
$\int K'(t)e^{-3t}\,dt=3\int K(t)e^{-3t}\,dt\ne0$，(3) 给
$$
      |\mathcal D_1 F_*(r)|
               \sim c_1 (rd)^{-2} e^{-3rd},\qquad c_1>0.          \tag{4}
$$

## 取随电荷移动的矩

仍记 $e=\exp(-\ell)/\sqrt d$。减小 $\eta$ 可设 $0<\eta<1/2$。取固定 $B>3/\eta$，令 $r$ 是 $B\ell/d$ 的最近整数。选[长距离余项 (1)](cubic.md#结论)中的 $\delta$ 小到 $\delta B<\sigma/2$，其中 $\sigma=2/5$ 不依赖 $\delta$。由 (4)
$$
              |\mathcal D_{m_J} F(r)|
                         \ge c e^2 (rd)^{-2}e^{-3rd}.              \tag{5}
$$

为比较谱矩，取 $X=X_{0,0}$ 和 $P=X^3-3\mathbb E[X^2]X$。两者都关于时间反射奇。按[零粗格空间动量](../gauge/branch.md#零粗格空间动量)，对 $r\ge2$，
$$
    -F(r)=\int e^{-(r-2)dM}\,d\mathcal M_{XP}(M),\qquad
           d\mathcal M_{XX}(M)=W(M)\,d\rho(M) ,
$$
其中 $W$ 如所引页 (3)，在正实轴有界。二乘二测度正，$PP$ 总量一致有界。可直接由[高斯图的有根绝对和](graph.md#带长度费用的绝对收敛)看出后一条。固定至多六个 $X$ 的截断量，对一个位置固定后其余位置的绝对和一致有界。对 $\log Z$ 作至多六次均值与源导数，只多付总支撑大小的固定幂，恢复真实 $X$ 后的外腿卷积用 $C$ 的一致行和，高斯二阶项也有此界。按普通矩分拆，$P$ 的两组三次式中各组次数奇，必有一项跨组，故平面和一致绝对有界。

差分对测度乘 $2\cosh(dM)-2\cosh(d m_J)$，精确消去最低原子。可取任一 $0<\eta'<\eta$，[余谱下界](proca.md#结论)在充分大的 $\ell$ 时排除其它 $M<3-\eta'$ 的支撑。$M\ge3+\eta$ 的部分至多 $C e^{-(r-3)d(3+\eta)}$，由矩阵 Cauchy 及两对角的有界性即得。它在 (5) 中可忽略。其余部分由同一 Cauchy 至多
$$
          C e^{-(r-3)d(3-\eta')}\,
                     \rho_{\rm rem}((3-\eta,3+\eta))^{1/2}.
$$
因此该区间质量至少
$c e^4 (rd)^{-4}\exp(-2\eta' r d)$。取 $2\eta' B<\xi$ 得 (2)，也得 (1) 的剩余一侧。

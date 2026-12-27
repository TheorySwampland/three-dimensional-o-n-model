# 在全部磁维数范围恢复时间积分

**条件定理，研究推导待复核。** 取[法向时间积分](volume.md)中的三维最近邻零场自由 XY、$\beta_\chi$、W、U，沿用该文记号，**去掉该文 (1)**。这里只用已知的 $1/2<\Delta<3/4$ 和 $D_2>2\Delta$。设
$$
             \alpha=\Delta-\tfrac12,\qquad
             \rho=\min\{D_2-2\Delta,\ 3/4-\Delta\}>0,\qquad
             p_*=\frac{2(\rho+\alpha)}{\rho+2\alpha}>1 .
$$

## 结论

令 $a(x,z)$ 为有界紧支切向、法向联合磁窗。固定法向 $e$，在其零面上取 $A_z^0=\Phi_0(a(\cdot,z))$，定义
$$
       I_s(a)=\int_{\mathbb R}\tau_z U_s(A_z^0)\,dz .
$$
对任意 $1<p<p_*$ 和
$$
          0<\nu<(2/p-1)\rho-(2-2/p)\alpha,
$$
存在原场变量 $\Psi_e(a)$ 满足
$$
     \boxed{\qquad
       \|\Psi_e(a)\|_p+s^{-\nu}\|I_s(a)-\Psi_e(a)\|_p
                           \le C_{p,\nu}\|a\|_\infty,\qquad 0<s\le1 .
           \qquad}                                                  \tag{1}
$$
常数可依赖支撑盒。极限满足[法向时间积分 (2)–(3)](volume.md#结论)的所有性质。特别地，它只用 $a$ 高度所在的任一开带内的磁记录，和支撑外有正距的有界磁读数 $F$ 的配对为
$$
               E[\Psi_e(a)F]=\int a(x,z)
                          \Gamma_{(x,z),e}(F)\,d^2x\,dz .
                                                                    \tag{2}
$$
未由此推出切向局部可测性。

## 消矩组合的时间积分

取 $\|a\|_\infty\le1$。取 $\epsilon>0$ 任意小，[热磁腿 (1)](packet.md#结论)中 $\lambda=1/2$，指数取 $\rho-\epsilon$，消矩阶数为 $m$。对其中任一容许的 $J_s$，写
$$
              V_z=J_s(A_z^0),\qquad h=\sqrt s .
$$
由该式及[单腿矩界 (3)](array.md#一枚线性磁腿)，对每个 $1<b<2$，
$$
              \|V_z\|_b\le C_{\epsilon,b} s^{-\alpha-\epsilon},
                   \qquad \|P_h V_z\|_1\le C_\epsilon s^{\rho-\epsilon}.
$$
可测性同[原时间积分](volume.md#分成一批时间鞅差)。将 $V_z$ 平移至高度 $z$ 后，减去高度 $z-h$ 处的预测，按步长 $h$ 分成一批鞅差。用该文 (5) 的第一个估计，预测部分按一阶积分，得
$$
         \left\|\int\tau_z V_z\,dz\right\|_1
                \le C_{\epsilon,b}\big[
                   s^{(1-1/b)/2-\alpha-\epsilon}+s^{\rho-\epsilon}
                                      \big] .
$$
因 $1/4-\alpha=3/4-\Delta\ge\rho$，取 $b$ 充分接近二，右侧至多 $C_\epsilon s^{\rho-2\epsilon}$。整积分未拆时的 $b$ 阶范数上界仍为 $C_{\epsilon,b}s^{-\alpha-\epsilon}$。按 $1/p=\theta+(1-\theta)/b$ 插值，取 $\epsilon$ 充分小、$b$ 充分接近二，使
$$
                \theta(\rho-2\epsilon)-(1-\theta)(\alpha+\epsilon)>\nu .
$$
所以
$$
                \left\|\sum_i c_i I_{k_i s}(a)\right\|_p\le C s^\nu.
                                                                    \tag{3}
$$
指数和 $m$ 可在指定 $K$ 之前选定。

## 逐个撤去消矩因子

以 $\mathsf T$ 表把参数 $s$ 换成 $2s$。设
$$
          \widetilde I_s=
                 \prod_{j=1}^{m-1}\frac{1-2^{-2j}\mathsf T}
                                           {1-2^{-2j}}\,I_s(a).
$$
空乘积取一。每个因子都保持常数，且 $\widetilde I_s$ 的组合消去次数 $2,4,\ldots,2m-2$。故当 $s/2\le s'\le s$ 时，$\widetilde I_s-\widetilde I_{s'}$ 消去从零次起的全套偶矩，所有相对尺度在 $[1/2,2^m]$ 内，系数绝对值之和只依赖 $m$。用 (3) 即得
$$
                       \|\widetilde I_s-\widetilde I_{s'}\|_p
                                                    \le C s^\nu .
$$
沿二进尺度求和，再用任意可比尺度的同一界，得到 $\widetilde I_s$ 在 $L^p$ 中的极限 $\Psi$，余项至多 $C s^\nu$。固定紧区间 $0<s_0\le s\le s_1\le1$ 上 $I_s$ 一致有界，故从充分小的固定 $s_0$ 起步还给 $\|\Psi\|_p\le C$。

现设 $Y_s=(X_s-cX_{2s})/(1-c)$，$c=2^{-2j}$，$j\ge1$，且已知 $\|Y_s-\Psi\|_p\le C s^\nu$。$X$ 为余下有限个消矩因子作用于 $I$ 的结果。取 $s_0$ 足够小使所有仍需使用的尺度不超过一。令 $n$ 满足 $s_0/2<2^n s\le s_0$，则
$$
    \|X_s-\Psi\|_p
       \le C(1-c)s^\nu\sum_{k=0}^{n-1}(c2^\nu)^k
                       +c^n\|X_{2^n s}-\Psi\|_p
       \le C' s^\nu .
$$
最后一步用 $\nu<1$ 及 $c\le1/4$。有限次递推即得 (1)，并由原积分的极限唯一性知 $\Psi$ 与各参数选择无关。任一开带的可测性、相似变换律以及 (2) 采用[原证明末段](volume.md#分成一批时间鞅差)，那里只用极限存在和正距外测的[孔外比较 (4)](order.md#带外对偶的快慢两界)，无需该文的磁维数附加限制。

# 梯度淬火环境中单点均值的旋转协变

## 结论

采用[独立高斯边噪声](quenched.md)的三维模型，$N\ge2$，$\sigma>0$。记 $O$ 为任意内部正旋转，$O\eta$ 逐边作用，$\tau_x$ 为空间平移。若联合律 $\mathcal Q(d\eta,ds)$ 平移不变、环境边缘为独立高斯、给定环境的自旋条件律为对应的无限格 Gibbs 态，则零均匀场下
$$
 M_i(\eta)=\mathbb E_{\mathcal Q}[s_i\mid\eta]
 \quad\text{满足}\quad
 \boxed{\qquad M_i(O\eta)=O M_i(\eta) .\qquad}                       \tag{1}
$$
等式对每个固定 $O$ 几乎处处成立。亦可同时选出满足旋转协变的版本。定理没有要求给定环境后的 Gibbs 态唯一，也没有推出所有高阶读数的旋转协变。

使用的定量估计如下。设 $\phi(\eta)$ 是有界连续可微的局部环境向量函数，一阶导数有界，且
$$
       \mathbb E\phi=0,\qquad
       \bar\phi(\eta)=\int_{SO(N)} O^{-1}\phi(O\eta)\,dO=0 .          \tag{2}
$$
取归一化 Haar 概率。将均匀场替换为实参数 $a$ 乘
$$
                      F_\phi=\sum_i \phi(\tau_i\eta)\cdot s_i .
$$
以 $p_\phi(a)$ 记相应每点淬火压强，则
$$
 \boxed{\qquad
     0\le p_\phi(a)-p_\phi(0)\le C_\phi |a|^{5/4}\qquad (|a|\le1).
 \qquad}                                                            \tag{3}
$$
常数可依赖 $N,\beta,\sigma$。对未要求 $\mathbb E\phi=0$ 的情形，可另用[均匀场的估计](pin.md)。压强极限仍由有界平均切边代价得到，跨块的场读数因支持固定只影响表面积阶。

## 一　旋转整组内边

取有限周期图，边长 $L$。令
$$
 G(\eta)=\log Z_L(a,\phi;\eta),\quad
 G^O(\eta)=G(O\eta)=\log Z_L(a,\phi^O;\eta),\quad
                    \phi^O(\eta)=O^{-1}\phi(O\eta).
$$
后一式用全部自旋作同一变量代换。若 $A$ 为半径 $r$ 盒的全部内边，$L>8r+8$，则
$$
   \left\|\mathbb E[G-G^O\mid\eta_A]\right\|_\infty
                      \le C_\phi(r+|a|r^3) .                         \tag{4}
$$
说明相对于[正负均匀场的旋转](quenched.md#一旋转时保留每条边两端的角差)的两处改变。先取一个固定平面内的转角 $\theta$，定义
$$
     b(\theta)=\mathbb E_{\eta_{A^c}}G(O(\theta)\eta_A,\eta_{A^c}).
$$
在原来的截断转角中，把内部的 $\pi$ 替换为任意 $|\delta|\le\pi$。取相反的两个变换时，中点角的边噪声误差仍按角差平方控制，内部给定噪声的误差为零。$\phi$ 的支持只使变动的场项数增至 $C_\phi r^3$，每项模至多 $|a|\|\phi\|_\infty$。由对数配分的凸性，
$$
       b(\theta+\delta)+b(\theta-\delta)-2b(\theta)
                           \ge -C_\phi(r+|a| r^3).
$$
取 $\theta$ 为最大点，$\theta+\delta$ 为最小点，第三个值不超过最大值，即得振幅界。任一 $O\in SO(N)$ 可分为有界多个平面旋转，界只依赖 $N$，从而得 (4)。

## 二　乘局部环境读数的电流

取二进 $R$，记 $B=[0,R)^3\cap\mathbb Z^3$，$\xi$ 为[从原点到盒平均的实流](quenched.md#二从一个点流向整个周期图)，支在 $B$ 中，
$$
         \nabla^*\xi=\delta_0-|B|^{-1}\mathbf1_B,\qquad
                     \|\xi\|_2\le C,\quad \|\xi\|_1\le C R .
$$
最后一步直接按每级流量 $O(r)$ 求和。将该流的起点移到 $x$ 后记为 $\xi_x$。取 $x\in B$ 全部平移，构造环境变量的向量场
$$
       v_e=|B|^{-1}\sum_{x\in B}\xi_x(e)\,\phi(\tau_x\eta),
       \qquad
       W=\sum_{e,b}\left(\eta_e^b v_e^b-
                              \partial_{\eta_e^b}v_e^b\right).
$$
这些量只读一个半径 $C_\phi R$ 的盒内边。只要 $L$ 足够大，
$$
                            \|W\|_2\le C_\phi R^{-3/2}.              \tag{5}
$$
确实，高斯分部积分给
$$
 \mathbb E W^2
  =\mathbb E\left(\|v\|_2^2+\sum_{i,j}\partial_i v_j\partial_j v_i\right)
  \le\mathbb E\left(\|v\|_2^2+\|\nabla_\eta v\|_{\rm F}^2\right),
$$
$i,j$ 遍历实边坐标。先对光滑函数分部积分两次可得等式，再对有界且一阶导有界的局部函数作光滑化。第一项展开后，若两个根的环境窗口不交，则对应期望为零，因为 $\phi$ 均值零。第二项中不交窗口的导数支撑不交，乘积内积直接为零。其余根对数至多 $C_\phi |B|$，每对流的内积至多 $C$，即得 (5)。

令 $M_i^a(\eta)$ 和 $\widetilde M_i^a(\eta)$ 为 $\phi,\phi^O$ 的两个有限图自旋均值。按 (4)–(5) 作高斯分部积分，
$$
 \left|\mathbb E\sum_e v_e\cdot\nabla_{\eta_e}(G-G^O)\right|
      =|\mathbb E W(G-G^O)|\le C_\phi R^{-3/2}(R+|a|R^3).
$$
对边场求导，主项为 $\sigma\nabla(M^a-\widetilde M^a)$。额外项模至多 $C_\phi |a|$，因为每个环境坐标只影响有界多个局部场。$\sum_e|v_e|\le C_\phi R$。用散度及环境平均下的平移对称，
$$
 \left|\mathbb E\,\phi(\eta)\cdot
         \left[M_0^a-\widetilde M_0^a
           -|B|^{-1}\sum_{i\in B}(M_i^a-\widetilde M_i^a)\right]\right|
      \le C_\phi(R^{-1/2}+|a|R^{3/2}+|a|R).
$$
最后的盒平均配对绝对值本身至多 $C_\phi R^{-3/2}$。例如第一份将平移移到 $\phi$ 上，得 $\mathbb E M_0^a\cdot |B|^{-1}\sum_{i\in B}\phi(\tau_{-i}\eta)$，仍用局部性和零均值。故取 $R$ 为不超过 $|a|^{-1/2}$ 的最大二进数，
$$
            |\mathbb E\,\phi\cdot(M_0^a-\widetilde M_0^a)|
                                     \le C_\phi |a|^{1/4}.           \tag{6}
$$
这要求 $L$ 大于 $C_\phi |a|^{-1/2}$。这里第二个旋转平均条件未用。

## 三　压强与所有平移不变联合态

按 (2) 在 $O$ 上平均 (6)，第二个根读数项消失，因为
$$
     \widetilde M_0^a(\eta)=O^{-1}M_0^a(O\eta),\qquad
     \int\mathbb E\phi\cdot\widetilde M_0^a\,dO
                       =\mathbb E\bar\phi\cdot M_0^a=0 .
$$
第一项是有限图每点压强对 $a$ 的导数。在 $a=0$ 此导数由旋转平均也为零。因此用有限图凸性即得
$$
 0\le p_{\phi,L}(a)-p_{\phi,L}(0)\le |a|\, C_\phi |a|^{1/4}
$$
对当前 $a$ 和足够大的 $L$ 成立。取热力学极限得到 (3)。

对任意题设的联合 Gibbs 律 $\mathcal Q$，用盒内条件 Gibbs 核、Jensen 和平均表面代价，如[均匀场末段](quenched.md#四用均匀场割线读出磁化)，
$$
          a\,\mathbb E_{\mathcal Q}\phi(\eta)\cdot s_0
                               \le p_\phi(a)-p_\phi(0).
$$
由 (3) 得根期望为零。若只要求 $\bar\phi=0$，先减去 $\mathbb E\phi$，仍满足 (2)，常向量部分由[零平均磁化](quenched.md)消去。对任意光滑有界局部环境测试 $\psi$，应用于 $\phi=\psi-\bar\psi$，得到
$$
             \mathbb E\,M_0\cdot\psi=\mathbb E\,M_0\cdot\bar\psi .
$$
此类测试在环境 $L^2$ 中稠密。旋转平均为正交投影，故 $M_0=\bar M_0$ 在 $L^2$ 中成立。对任意有界可测版本直接取 Haar 平均，得到一个逐环境旋转协变的版本。其平移给全部单点的版本，即 (1)。

这里只处理单点条件平均。对同一环境的不同平移不变联合态，并未从 (1) 证明它们有相同的单点均值，更未从单点均值推回全体局部律。

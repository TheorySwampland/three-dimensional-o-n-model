# 热浴交换子与隔行竖面的转移展开

本页使用[任意向量外场的两点定理](../center-plane/pair.md)。先把[平面热浴估计](../center-plane/layer.md)加强为双方窗口任意大时的最大相关界。再对真实柱的算子矩阵元同时选取互不相邻的竖面。由于每个面可在条件下保留整段柱长，至少 $k$ 个面都传递中心化信号的总和具有 $e^{-c k L}$ 型界，不需要乘以面组数。推导待复核。

## 与支撑点数无关的最大相关

设有限图上每点热浴投影的补为
$$
       D_i f=f-\mathbb E(f\mid s_{\Lambda\setminus\{i\}}),\qquad
       \mathcal L=\sum_i D_i.
$$
在图上取最大度 $\Delta$，假设非邻点的两个投影对易，且对所有实 $u$ 有
$$
   \langle D_i u,D_j u\rangle\ge
             -R_{ij}\|D_i u\|_2\|D_j u\|_2\qquad (i\ne j),
       \qquad \max_i\sum_j R_{ij}\le \theta<1 .                     \tag{1}
$$
$R$ 对称、非负、仅相邻时可非零。假定公共零空间只含常函数。在[平面估计](../center-plane/layer.md#平面估计)的球面模型中，度数至多四、$|J_e|\le0.2529N$、任意实向量外场均满足，$\theta=0.9998$。这些条件在固定任意点后仍保持于剩余图。

取两个不交支撑 $A,B$，$\phi$ 是图上实函数，在 $A$ 上为零、$B$ 上为 $d>0$，每边变化至多一。若 $\eta>0$ 满足
$$
         \theta_\eta=\max_i\sum_j R_{ij}
                        \cosh(\eta(\phi_i-\phi_j))<1,
$$
则任意分别支在 $A,B$ 的实平方可积 $F,H$ 有
$$
 \boxed{\quad
  |\operatorname{Cov}(F,H)|
    \le\frac{2\Delta\, e^{-\eta(d-1)}}{(1-\theta)(1-\theta_\eta)}
             \sqrt{\operatorname{Var} F\,\operatorname{Var} H}.
 \quad}                                                             \tag{2}
$$
可取 $d$ 为图距离，$\phi$ 为到 $A$ 的距离截在 $d$，用 $\theta_\eta\le\theta\cosh\eta$。在正方格上对两条平行直线段，$\phi$ 取相应坐标时有
$\theta_\eta\le 0.24995(2+2\cosh\eta)$，例如可取 $\eta=0.02$。

**证明。** 以 $F,H$ 已中心化，解 $\mathcal L u=F$，$\mathcal L v=H$。由 (1)，$\mathcal L^2\succeq(1-\theta)\mathcal L$，在常数正交补上逆有界。令 $a_i=\|D_i u\|_2$，则
$$
    \sum_i a_i^2\le\|F\|_2^2/(1-\theta),\qquad
          a_i\le\sum_j R_{ij} a_j\quad(i\notin A).
$$
第二式在 $D_i F=0$ 时用 $D_i u$ 测方程。以 $b_i=e^{\eta\phi_i}a_i$，将第二式乘 $e^{2\eta\phi_i}a_i$ 后求和，再把右边补齐全部 $i$。两方向合并得
$$
    \sum_i b_i^2
      \le\sum_{i\in A}a_i^2+
        \sum_{i,j}R_{ij}\cosh(\eta(\phi_i-\phi_j)) b_i b_j
      \le\frac{\|F\|_2^2}{1-\theta}+\theta_\eta\sum_i b_i^2 .
$$
同理，$c_i=e^{\eta(d-\phi_i)}\|D_i v\|_2$ 有对应界。

取 $\chi_i=\mathbf1_{\{\phi_i>d/2\}}$，$P=\sum_i\chi_i D_i$。则 $PF=0$，$P H=\mathcal L H$。因此有精确的流过切口的表示
$$
     \langle F,H\rangle
       =\langle u,P H\rangle
       =\langle[\mathcal L,P]u,v\rangle .
$$
非邻点投影对易，交换子只含切口上的 $[D_i,D_j]$。每条有向边的交叉内积模至多 $e^{-\eta(d-1)} b_i c_j$，因为 $\phi_j-\phi_i\le1$。用最大度与两侧平方和估计即得 (2)，所写常数允许按两方向分别计费。对应的条件期望算子在中心化子空间上的范数也服从 (2)，所以复函数同样适用。

## 同时保留多个竖面

取三个坐标 $x,y,z$，$z$ 作柱向，横截面为自由矩形，层间距一。取 $0<\beta\le0.2529N$，令 $T$ 是**首值归一**的物理一步转移，$\Omega>0$ 为二范数一的首向量。给定 $t\ge1$，以 $\mathbb P$ 表示在 $-1,0,\ldots,t,t+1$ 层上以 $\Omega$ 作两端的柱律。任意 $f,g\in L^2$ 相对于横层乘积先验，置
$$
    F=\frac{f(s_0)}{\Omega(s_0)},\qquad
    H=\frac{g(s_t)}{\Omega(s_t)} .
$$
则 $\|F\|_{L^2(\mathbb P)}=\|f\|_2$，$\|H\|_{L^2(\mathbb P)}=\|g\|_2$。对模至多一的实际路径读数 $D$，定义算子 $T_{t,D}$ 使
$$
       \langle f,T_{t,D}g\rangle=\mathbb E[\overline F D H] .
$$
当 $D$ 只读 $0,\ldots,t$ 时即真实 $t$ 步插入，$D=1$ 时为 $T^t$。

选一组横坐标 $I$，各 $i\in I$ 互不相邻，且读数 $D$ 不读其中任一面 $x=i,0\le z\le t$ 的点。给定这些面之外的所有自旋，记外部记录为 $Z$。这时各面条件独立，每面是任意实场下的二维最近邻球面模型。$-1,t+1$ 两层都已固定，故 $\Omega$ 不进入各面条件律。由 (2)，每面第零层与第 $t$ 层之间的最大相关不超过
$$
                \rho_t=\min(1,C e^{-\eta t}) .                      \tag{3}
$$
此处 $C$ 不依赖横向宽度、面的位置、总尺寸或外部记录。

给定 $Z$，将 $F$ 按第零层各被选横行的条件边缘分解成正交和 $F=\sum_{S\subset I}F_S$。$F_S$ 在 $S$ 上每一个横行变量均条件中心化，在 $I\setminus S$ 为常数。这是将各横行上的期望投影或其补取张量积。对 $H$ 在第 $t$ 层用相应分解。定义
$$
       \langle f,T_{t,D;S}g\rangle
              =\mathbb E[\overline{F_S}D H_S].
$$
则对任意复数 $a_S$，
$$
 \boxed{\quad
      T_{t,D}=\sum_{S\subset I}T_{t,D;S},\qquad
      \left\|\sum_{S\subset I} a_S T_{t,D;S}\right\|
                    \le\max_{S\subset I}|a_S|\rho_t^{|S|}.
 \quad}                                                             \tag{4}
$$
确实在 $Z$ 下，不同组交叉项由某一横行的均值为零而消去。每个 $S$ 上的配对按独立性是 $|S|$ 个中心化条件期望算子的张量积，用 (3)。其余横行给常数配对。对 $S$ 用一次 Cauchy–Schwarz，再在 $Z$ 上用一次，即得 (4)。因此在各面对中心化部分乘 $z_i$ 的算子多项式在 $|z_i|\le1/\rho_t$ 内均为收缩。特别对 $|S|\ge k$ 的全部项直接相加，范数至多 $\rho_t^k$。

## 在短时间导数中去掉多面项

以 $b$ 为真实自由端，$v_m=T^m b$，$H_0=-\log T$，$Z_n=\langle b,T^n b\rangle$。自由柱有 $2L$ 步。取
$$
                  t=2\lfloor L/3\rfloor,\qquad
                  m=L-t/2 .
$$
对[半步样本](../ising-ii/prism/layer.md#一步插入)中任意 $|a|\le L/4$，真实的相邻两层读数 $D_a$ 都在中央 $t$ 步内。先按模至多一归一。故有
$$
      \frac{f^{(l)}(a)}{l!}
       =\frac1{Z_{2L}}\sum_{p+q=l}
             \frac{(-1)^p}{p!q!}
             \langle H_0^p v_m,T_{t,D_a} H_0^q v_m\rangle.            \tag{5}
$$
这里两端取相同长度，求导先在实际读数的两边，再把导数沿各自的整步移到中央 $t$ 步以外。

在所有 $l=O(\log^3 L)$ 上，(5) 可将 $T_{t,D_a}$ 换成
$$
            \sum_{|S|\le C_0\log^2(2L)}T_{t,D_a;S}
$$
而误差至多 $e^{-c L\log^2(2L)}$。这里 $C_0$ 足够大即可，任意与真实读数不交的隔行选法均可，包括去掉标记所在面后选取所有奇面或所有偶面。

确实 $\|H_0^p v_m\|\le p!\sqrt{Z_{2m-2}}$，因为 $\sup_{s\ge0}s^p e^{-s}\le p!$。由[端部压强](../ising-ii/center.md#结论)，$Z_{2m-2}/Z_{2L}\le e^{C_1 L\log^2(2L)}$。而在 (4) 中 $|S|\ge k$ 的总和至多 $e^{-c_2 k L}$。合并二者即得。特别若中心平移不变性失败，按[有限阶版本](../ising-ii/prism/comb.md#有限阶的版本)，必有样本和阶数使上述少面部分本身很大。保留的子集数至多为 $e^{C\log^3(2L)}$，这相对于判据容许的第一阶代价 $e^{c L/\log(2L)}$ 很小。

也可以将中央时间间隔分成固定数目的长子段，各段长度至少是 $L$ 的固定正倍数，把真实插入放在其中一段内。在各段独立选取竖面组和两个横向中的任一方向，无插入的段用 $D=1$。每段截断后的算子仍由 (4) 得范数至多一，逐段作望远镜差即得同样的误差。这里各段的条件期望与首向量均在各自的矩阵元中使用，再把得到的算子按原次序相乘。

## 所余部分

若 $g/\Omega$ 不依赖某一被选横行，则包含该行的所有 $S$ 均有 $T_{t,D;S}g=0$，左侧也同样。尤其 $S\ne\varnothing$ 时 $T_{t,D;S}\Omega=0$。不过端向量 $H_0^p v_m/\Omega$ 可以依赖每个横行。且即使 $S=\varnothing$，相应算子仍通过外部变量 $Z$ 联结两端，被条件化的未选竖面全部保留。因此 (4) 不表示算子只支在 $|S|$ 个竖面上，也未得出 (5) 的少面部分符合短时间判据。

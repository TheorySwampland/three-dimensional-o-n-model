# 单个超一次纪录上的停后小集

**研究推导，待复核。** 三维零场临界自由 XY。仍用[同号点裂](scale.md)的 $a_r,b_r,X_r$，最大范数。取二进 $R$，这里只要求
$$
       X_l/X_R\le C_0(l/R)^{1+\alpha}\qquad(1\le l\le R)
                                                                     \tag{1}
$$
其中 $0<\alpha<1$。固定 $\max(3/2,3-\alpha)<\rho<3$，置
$$
       B(l)=\max_{1\le t\le l}(t/l)^\rho b_t,\quad
       D_l=b_R(R/l)^\rho,\quad \Gamma_R=R^3 b_R.
$$
在 (1) 下 $G(v)\asymp a_R$ 于 $|v|\asymp R$，$B(R)\asymp b_R$，用[普通到二荷的传递](../winding/record.md)；因此 $B(l)\lesssim D_l$ 对 $l\le C R$ 成立，常数可依赖 $C$。固定 $0<\delta_0\le1$，取 $|a-t|\asymp R$，在普通桥 $a\to t$ 上按二点归一。读实际时间，在任一到达步停下，不读该次停留和是否结束，可用独立随机数。记已读位置含停点为 $\mathcal P$，当次起的余时间为 $T^+$，若未停则所计量置零。

在 $V=a+Q_{\lceil R/\delta_0\rceil}$ 内取停下时已知的任意集合 $E$。对 $0<\theta<1-\rho/3$，
$$
 \boxed{\begin{aligned}
    \mathbb E T^+(E)/\Gamma_R
        &\lesssim_\theta(1/R+\mathbb E |E|/R^3)^\theta,\\
    \mathbb E T^+\{y\in V:\operatorname{dist}(y,\mathcal P)\le h\}/\Gamma_R
        &\lesssim_\theta ((1+h)/R)^\theta,\qquad 0\le h\le R.
 \end{aligned}}                                                       \tag{2}
$$
这是[真实停时的稀疏集](../amplitude/sparse.md)在单个纪录的版本，允许 $\rho$ 接近三；与[终点窗的停后小集](../virial/adaptive.md)相比，两端都已指定。

## 不同距离的局部荷表

任意固定 $n$ 枚普通或二荷，$r_i$ 为各自到其它标签的最近距离，下截到一。无须 (1)，有
$$
         C(P)\lesssim_n
             \prod_{i:\,|q_i|=1}\sqrt{a_{r_i}}
             \prod_{i:\,|q_i|=2}B(r_i).                              \tag{3}
$$
这里 $C(P)$ 为复荷矩，$q_i$ 为第 $i$ 枚标签的荷。沿用[不同长度的辅助偶极](../row.md)。该文对每个远点取 $h_i\asymp_n r_i$ 的偶数，普通端的单位保持为 $\sqrt{U_i}=\sqrt{g(h_i)}$，令二荷单位改为 $B_i=B(h_i)$。只须在六面投影处重证
$$
      \|z_{b_i}^2\bar z_{a_i}\|_{\rm refl}
                         \lesssim\sqrt{U_i}B_i
$$
其中 $a_i,b_i$ 为该文偶极两点。
直接按[单一偶极的投影 (3)–(4)](../../embedding/association/harmonic-row.md#一个小偶极上的加荷)计算。该段只用 $b_{h_i}\lesssim B_i$，以及距中心至少 $h_i$ 的一访至多 $C B_i$，后者由[任意半径的一访 (1)](../../embedding/association/residence-power.md#结论)成立。换到横向偶极时普通配对始终只付 $g(h_i)$。因此其余背景换向、行和与去掉二荷的权重消去原样成立。最后 $B(h_i)\lesssim_n B(r_i),\ g(h_i)\lesssim_n a_{r_i}$，证得 (3)。

## 小盒的最高占据

对每个固定 $\xi<3-\rho,\ \xi>0$，有
$$
     \left\|\sup_{w\in V,\ 1\le l\le R}
          \frac{T(w+Q_l)}{\Gamma_R(l/R)^\xi}\right\|_{L^p}
                  \lesssim_{p,\xi}1
                 \qquad(1\le p<\infty).                              \tag{4}
$$
$T$ 表示全程时间。取充分大的固定奇数 $n$。在边长 $l$ 格胞内抽 $n$ 个相隔至少 $l/N$ 的时间标记，与两端都至少距 $l/N$，其中 $N$ 是足够大的固定整数。由[奇数个标记 (2)](../../embedding/association/harmonic-bridge.md#保留两根普通腿)及 (3)，其有序或无序时间积分和至多
$$
           C_{n,N}\frac{a_l}{a_R}(l^3D_l)^n
              \lesssim_{n,N}\Gamma_R^n(l/R)^{n(3-\rho)-2}.
$$
若按时间独立抽样满足分离的条件概率不到一半，则某个边长 $l/N$ 的子格承载固定比例的总时间，比例只依赖 $n$。于是与[全程分格](../amplitude/occupation.md#允许重访)相同，取 $N$ 充分大用 $n(3-\rho)-2>3$ 即可吸收 $N^3$ 个子格；底层用 $T_i\le1$ 及 $\Gamma_R\gtrsim R^{3-\rho}$。求各档 $O((R/l)^3)$ 个覆盖盒的和，令 $n(3-\rho-\xi)>5,\ n>p$ 即得 (4)。

## 保留空隙的停后标记

固定 $0<\theta<\theta'<1-\rho/3$。设 $d\le \nu\le C$，$d\ge K/R$，其中 $K$ 充分大。若 $|E|\le\nu R^3$ 且 $\operatorname{dist}(E,\mathcal P)\ge dR$，则对所有充分大的固定奇数 $n$，
$$
          \mathbb E [T^+(E)/\Gamma_R]^n
                      \lesssim_n d^{-C_*}\nu^{n\theta'} .           \tag{5}
$$
$C_*$ 只看固定几何与 $\alpha,\rho$，不随 $n$ 变。取 $l=\lfloor c_1 R\nu^{1/3}\rfloor$，常数足够小。若按 $E$ 中余时间抽出 $n$ 个标记后，彼此及到原两端相距至少 $l$ 的条件概率不足一半，则某个 $O(l)$ 盒含有固定比例的余时间，可用 (4)，取 $3\theta'<\xi<3-\rho$。只需剩余的分离部分。可先假设 $d$ 小，且 $d^2R$ 足够大。

在 $1\le i\le c_2 dR$ 的二幂中取 $s$ 最大化 $X_i/i^{\alpha/2}$。于是
$$
   s/R\gtrsim_{c_2}d^2,\qquad
        g(js)\asymp_j a_s\quad(j>0\text{ 固定}).
$$
前者由 (1) 和 $X_{c_2dR}\gtrsim_{c_2}d^2 X_R$ 得到，后者用所选最大性给出的历史界删去固定比例内盒，再由轴对数凸外推。取 $c_2$ 充分小。距离前缀至少 $dR$ 的标记 $x_i$ 处有
$$
                  G_*(x_i,x_i+s e_1)\gtrsim a_s ,
$$
$G_*$ 是停时后的余二点。确实原格对应桥离开半径 $dR/2$ 的代价至多 $C a_{dR}\lesssim c_2 a_s$。下界系数仅依赖 $\alpha$，故 $c_2$ 可以先定小。还可要求 $s\ll l$。

现用[两活动端的同时交换](../amplitude/sparse.md#两个还未同址的负端)。记 $u$ 为活动点，$d\omega$ 为此前缀传递权。后段标记的未归一积分由
$$
       C_n\int\sum_{x_i\in E}^{*} C_*(P)\,d\omega,\qquad
           P=2\sum_i\sigma_i x_i-u-t,\quad\sum_i\sigma_i=1
$$
上界，星号保留上述分离，$\sigma_i=\pm1$，求有限种排列。令 $I=\{i:\sigma_i=1\}$，$k=|I|$，$y_i=x_i+s e_1$，
$Q=\sum_{i\in I}(x_i-y_i)$。
有 $C_*(Q)\gtrsim_n a_s^k$，用[偶极下界 (4)](../amplitude/match.md#每次另选辅助位置)的证明，其中跨中心二点至多 $C a_l\lesssim(s/l)a_s$。以下允许先按 $n$ 取小 $c_2$，它只影响固定常数。由差向从 $u,t$ 同时交换，取两个不同标签 $\zeta,\zeta'$ 于 $x_i,y_i,\ i\in I$，得
$$
 C_*(P) C_*(Q)\le
  \sum_{\zeta,\zeta'} C_*(P+u+t-\zeta-\zeta')
                              C_*(Q+\zeta+\zeta'-u-t).
$$
若其中有 $j$ 个 $x_i$，第一因子用 (3) 至多 $C_n a_s D_s^2 D_l^{\,n-j-2}$。因为只有两枚普通腿，至多两枚二荷同所在的辅助腿相距 $s$ 而非 $l$。

第二因子按实际配偶保留连到 $u,t$ 的两条路。如其正端在二荷，再保留该二荷的另一条路。其余正单腿和正二荷分别连到辅助负腿，先抽保留路再估其余，每一正单腿付 $C a_s$，每一正二荷付 $C a_s D_s$，由 Ginibre 及 (3)。保留的路至多涉及四个标记坐标，将这些坐标扩大到 $V$，仍保留分离。放开保留路的配偶指派，积分前缀后活动负端 $u$ 还原为 $a$，再用 (3)。
若两条路通往同一二荷，还原后的一枚二荷与两根普通腿至多 $C a_sD_s$；否则有 $i=0,1,2$ 枚保留二荷和四枚普通腿，至多 $C a_s^2 D_s^i$。合计 $C_n a_s^k D_s^j$。剩下坐标各至多 $\nu R^3$ 种选择，得到分离部分除以 $a_R\Gamma_R^n$ 后的费用
$$
       C_n\nu^{n-4}(a_s/a_R)(D_s/b_R)^4(D_l/b_R)^{n-4}
            \lesssim_n d^{-28}\nu^{(n-4)(1-\rho/3)} .
$$
这就给 (5)。

若 $d^2R$ 有界，可不要求空隙。先舍去停点在 $a+Q_{R^3}$ 外者，概率 $O(R^{-2})$ 由触面界给出；这部分只在 (2) 中以 (4) 付 $O(R^{-1})$。剩下传递权总和至多 $C R^9$，在最后一次入边割开即可，见[最窄层](../amplitude/sparse.md#补上最窄层)。对任意余图及上述 $\nu$，有
$$
     \int T(E)^n\,d\mu^{*}_{ut}\lesssim_n
                           \Gamma_R^n \nu^{n(1-\rho/3)}
$$
无需端距。确实按 (4) 同样分离取 $l\asymp R\nu^{1/3}$，小盒内递推去掉 $a_l/a_R$，两枚普通端的费用至多常数，即使重合也可用一；$E$ 的分离部分则直接用 $(\nu R^3)^nD_l^n$。每个固定 $E$ 均可用于本次余图。
因 $R^9/a_R\lesssim R^{12}\lesssim d^{-24}$，故 (5) 对截去远停点后的记录仍成立。

## 体积分层

由[小盒命中](../../non-gaussianity/transport/box.md)，距全部路径 $dR$ 内的 $V$ 中点数均值至多 $C d R^3$，$1/R\le d\le1$。确实距近端 $t_0\ge 32dR$ 的点命中概率至多 $C(dR/t_0)(a_{t_0}/a_R)\lesssim d(R/t_0)^{3-\alpha}$，故按二进壳求和。将距前缀 $h$ 内的点按到 $\mathcal P$ 的距离分为二进层 $[dR,2dR]$ 及最末宽 $O(1)$ 的层。在各层对 $|E|/R^3$ 按 $\le d$ 及 $(2^{j-1}d,2^jd]$ 分档，后一概率至多 $C2^{-j}$。由 (5) 及 Hölder，总费用至多
$$
       C_n d^{\theta'-C_*/n}
           \sum_{j\ge0}2^{-j(1-1/n-\theta')}\lesssim d^\theta
$$
取 $n$ 足够大。对各层求和即得 (2) 次行；远停点在分层前已一并舍去。第一行令 $d=\max(K/R,\mathbb E|E|/R^3)$，近处用次行，远处直接按刚才的体积分档。若 $d$ 不小则总时间界足够。

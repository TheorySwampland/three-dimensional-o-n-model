# Q1　逐键相对响应与横向核

沿用[环带响应](annulus.md)的 $M,D_d,r_d$，固定 $K_0\Subset(0,\infty)$，$\beta\in K_0$，均匀场 $0<h\le 1$，偶周期盒。记
$$
 k_d=K_{0u}+K_{0v},\qquad K_{ij}=\langle Y_iY_j\rangle,\qquad
 \eta_N=\begin{cases}2/3&N=3,4,\\1/2&N\ge5.\end{cases}
$$
这里 $Y$ 垂直于场轴 $X$。有常数 $C=C(N,K_0)$ 使
$$
 \boxed{\qquad |D_d|\le C\min\{k_d/M,\ k_d^{\eta_N}\} .\qquad}       \tag{1}
$$
第二项在 $M\downarrow0$ 时没有损失。估计控制的是净响应，不能直接拆给条件符号项与振幅项。

## 加入自由球面点

第一项来自[三分量两窗估计](../os/vector/qubit.md)和[更高分量两窗估计](../os/vector/energy.md)。窗相交时也可直接用有界性及 $K_{00}$ 一致正。下面取增广零场图，场由公共点 $g$ 到每点强度 $h$ 的边实现。用尖括号下标 $+$ 表示此图的均值。写 $a=0$，
$$
 C_{ij}=s_i\cdot s_j,\quad q_{ij}=\langle C_{ij}\rangle_+,\quad
 G_{ij}=q_{ij}/N,\quad
 W_{ij|kl}=\langle s_i^1 s_j^1 s_k^2 s_l^2\rangle_+ .
$$
由齐次性，$q_{ig}=M$ 对原图的所有点 $i$ 成立。对原图点，固定 $s_g=e_X$，由[纵横协方差比较](../ising-ii/lorentz.md)式 (6) 得
$$
 0\le q_{ai}=M^2+\operatorname{Cov}(X_a,X_i)+(N-1)K_{ai}
       \le M^2+N K_{ai}.                                           \tag{2}
$$
用 $P,Q,S$ 依次标记 $ag|uv,au|gv,av|gu$，$B_{ij|kl}=G_{ij}G_{kl}$。球面四腿配对给出
$$
 M D_d=N^2(W_P-B_P)+N(W_Q+W_S).                                  \tag{3}
$$
这里所有 $W$ 均非负，并且 $B_P\le M/N^2$，$B_Q+B_S=M(q_{au}+q_{av})/N^2$。

令 $q=q_{au}+q_{av}$。对[四腿半正定比较](../continuity/cut.md)式 (1) 的二阶子式用两次，得
$$
 \begin{aligned}
 W_Q+W_S&\le(\sqrt{B_Q}+\sqrt{B_S})^2\le 2Mq/N^2,\\
 |W_P+W_Q-B_P-B_Q|&\le 2\sqrt{B_P B_Q}.
 \end{aligned}
$$
第二次固定外腿 $a,v$，变化腿为 $g,u$。所以 $|W_P-B_P|\le C M\sqrt q$。除以 $M$ 后 (2) 和 (3) 给
$$
 |D_d|\le C(M+\sqrt{k_d}).
$$
若 $M\le\sqrt{k_d}$ 即得所需，否则使用第一项 $C k_d/M$。这证明任意分量数下的 $1/2$ 次幂界。

## 三、四分量的加强

由[两色聚簇](../os/vector/cluster.md)式 (1)，对两组 $ag$ 和 $uv$ 分别用任意固定颜色 $i,j$，有
$$
 |\operatorname{Cov}_+(s_a^i s_g^i,s_u^j s_v^j)|\le B_Q+B_S.
$$
对 $i,j$ 求和并除以 $M$，直接得到
$$
 |D_d|\le q\le 2M^2+N k_d.
$$
在 $M\le k_d^{1/3}$ 用此式，其余用 $C k_d/M$，得到 (1)。

负部还可改进常数。取 $F_{ij}=s_i^1s_j^1+s_i^2s_j^2$。条件于第一平面的平方振幅，平面方向为铁磁 XY，故两点积的条件协方差非负，两个条件均值都随振幅增加。振幅律在 $N=3,4$ 满足 FKG，见同文的两块分解。于是
$$
 0\le\operatorname{Cov}_+(F_{ag},F_{uv})=4(W_P-B_P)+2(W_Q+W_S).
$$
由异色比较 $W_Q\le B_Q,\ W_S\le B_S$，代入 (3) 得
$$
 D_d\ge-\frac{N-2}{2N}q.                                          \tag{4}
$$

## 短温区间内可以删除的半径

对每个固定整数 $L\ge1$，充分小的 $h$ 及随后充分大的 $n$ 有
$$
 \sup_{\beta\in K_0}\ \sum_{r_d<L}|D_d|\le C L^{3-\eta_N}.           \tag{5}
$$
这里 $C$ 与 $L$ 无关，两个阈值允许依赖 $L$。只需证 $\sum_{|i|_\infty\le L}K_{0i}\le C L^2$，因为每个点最多被计六次，然后对 (1) 用 Hölder。

说明上述一致性。若横向核和的断言失效，固定 $L$，取 $h_j\downarrow0$，$n_j\to\infty$ 充分大使每点压强在 $0,h_j$ 的有限体积误差至多 $h_j^2$，并取坏点 $\beta_j\to\beta_0\in K_0$。这个压强精度对紧集一致，由压强的等度 Lipschitz 性可知。凸性和[零场压强右导数](../os/vector/trade.md)给
$$
 M(\beta_j,h_j,n_j)\ge m_*(\beta_j)-2h_j .
$$
由[连续性和零场分类](../continuity/sphere.md)，任何局部极限都是 $\beta_0$ 的平移不变零场 Gibbs 态，纵向均值等于 $m_*(\beta_0)$。故几乎每个平移遍历分量的横向均值为零。对盒 $B=[-L,L]^3$ 在每个分量用[高斯支配](../continuity/ergodic.md)式 (2)，再混合，得
$$
 \sum_{x,y\in B} K^{\rm lim}_{xy}
 \le\beta_0^{-1}\langle\mathbf1_B,(-\Delta)^{-1}\mathbf1_B\rangle
 \le C L^5 .
$$
最后用三维格林核上界 $C/(1+|x-y|)$。每个 $|i|_\infty\le L$ 出现至少 $(L+1)^3$ 次，$K^{\rm lim}_{xy}\ge0$，故取足够大的一致常数即矛盾。

由 (5)，[环带响应](annulus.md)式 (1) 的内截断条件可改为
$$
 \boxed{\quad \delta L^{3-\eta_N}\le c .\quad}                       \tag{6}
$$
事实上先固定 $\delta$ 和允许的最大 $L$，再取小场大体积即可。因此减半区间上可删去半径 $c'\delta^{-3/7}$（三、四分量）或 $c'\delta^{-2/5}$（其余分量）的内球，远端截断不变。结论对删去两端后的净和成立，随后才可舍掉环带内的非负条件符号项。这仍未控制整个剩余环带。

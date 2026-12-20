# 在分离集上逐点比较双向 Ising 响应

对两个不交端场的 Ising 配分交比，可在任一中间分离集上逐点支付**两个单侧磁化的乘积**。每次用到的图都可删去此前已读的点。这个估计将[任意外角的局部折叠代价](fold.md)化为冻结振幅下的传输，并可用于[两色符号的整块交比](../../ising-ii/annulus/split.md#整块交比)。

## 有限图定理

任取有限铁磁 Ising 图 $G=(V,E)$，边强 $J_{ij}\ge0$，实背景场 $w$，非负场 $h,k$。在 $w+s h+t k$ 场中记配分函数为 $Z_{st}$，$s,t\in\{+1,-1\}$。记
$$
            T=\log\frac{Z_{++}Z_{--}}{Z_{+-}Z_{-+}}\ge0 ,
$$
非负性由磁化对场的单调性。设删去 $S$ 后没有分量同时接触 $\operatorname{supp}h$ 和 $\operatorname{supp}k$，即每个分量至多含有一类非零场点。允许 $S$ 自身读到两类场。

将 $S$ 按任意顺序写成 $i_1,\ldots,i_m$。在删除 $i_1,\ldots,i_{j-1}$ 后的诱导图 $G_j$ 上取
$$
              a_j=\langle\sigma_{i_j}\rangle_{G_j,h},\qquad
              b_j=\langle\sigma_{i_j}\rangle_{G_j,k}.
$$
每次**只留所列的一种场**，既无背景场，也无从已删除点产生的场。令
$$
   D=\max_{i\in S}\left(|w_i|+h_i+k_i+\sum_v J_{iv}\right).
$$
则
$$
      \boxed{\qquad T\le 8\cosh^2(D)\sum_{j=1}^m a_j b_j .\qquad}      \tag{1}
$$

特别是 $w=0$ 时，$\log(Z_{++}/Z_{+-})=T/2$。定理不要求在两端图上有大小一致的度数界，只在 $S$ 的点使用 $D$。空分离集时直接有 $T=0$。

### 固定分离集后的恒等式

记 $\rho_{st}$ 为四份概率在 $S$ 上的边缘。给定任意符号表 $\xi$ 于 $S$，各外部连通分量的配分因子至多依赖 $s,t$ 之一，而 $S$ 本身的场是加性的。故
$$
     \frac{\rho_{++}(\xi)\rho_{--}(\xi)}
               {\rho_{+-}(\xi)\rho_{-+}(\xi)}=e^{-T}.                 \tag{2}
$$
取负对数，按 $\rho_{++}$ 平均，得到
$$
      T=D_{\rm KL}(\rho_{++}\Vert\rho_{--})
           -D_{\rm KL}(\rho_{++}\Vert\rho_{+-})
           -D_{\rm KL}(\rho_{++}\Vert\rho_{-+}).                      \tag{3}
$$
只留第一个相对熵会产生两个响应的平方和。保留另两项即可只付乘积。

### 条件 Bernoulli 比较

在任意共同的前缀取值下，记四个条件取正概率依次为
$$
    p=\rho_{++}(+\mid\text{前缀}),\quad q=\rho_{--}(+\mid\text{前缀}),
    \quad v=\rho_{+-}(+\mid\text{前缀}),\quad u=\rho_{-+}(+\mid\text{前缀}),
$$
都读第 $j$ 个位置。它们在 $[\delta,1-\delta]$ 内，$\delta=(1+e^{2D})^{-1}$，因为给定其余所有点也有此界。由铁磁单调性 $q\le u,v\le p$。更精确地，
$$
     0\le p-u,\ v-q\le a_j,\qquad
     0\le p-v,\ u-q\le b_j.                                          \tag{4}
$$
这是 [Ding、Song、Sun 定理 1.1](https://arxiv.org/pdf/2107.09243#page=2)。比较 $s=\pm1$ 时，在 $G_j$ 上把 $w+t k$ 加上前缀的固定符号产生的场作为共同实场。两磁化之差至多是只加 $h$ 与只加 $-h$ 的磁化差 $2a_j$。概率差只取一半。交换两场证明其余部分。

对 Bernoulli 相对熵 $d(p,x)$ 有
$$
         -\partial_x d(p,x)=\frac{p-x}{x(1-x)} .
$$
故在 $[q,p]$ 上，该导数的绝对值至多 $4\cosh^2(D)(p-q)$。在 (3) 按链式法则拆开的第 $j$ 项，分别丢掉两个减项之一，得到
$$
 \begin{aligned}
  d(p,q)-d(p,v)-d(p,u)
    &\le4\cosh^2(D)(p-q)\min(v-q,u-q)\\
    &\le4\cosh^2(D)(a_j+b_j)\min(a_j,b_j)
       \le 8\cosh^2(D)a_j b_j .
 \end{aligned}
$$
对 $\rho_{++}$ 前缀取平均后求和即得 (1)。这也允许逐点根据**已经读取**的共同符号表决定下一点，此时右侧取整个随机顺序在 $\rho_{++}$ 下的期望。特别地，估计没有把不同前缀下的条件概率相互比较。

## 用于冻结外部振幅的局部折叠

取[局部折叠](fold.md)的 $W$ 和 $\ell(W)=-\log R(W)$。以下各个 Ising 量只读 $W$ 外振幅。第一色在 $V=W^c$ 上的边强为 $J_{ij}=\beta r_i r_j$，另记
$$
                h_i=\beta r_i\,\#\{v\in W:v\sim i\}.
$$
这是把 $W$ 中的第一色坐标全设成一时得到的场。
令 $P$ 是外图零场正边界极限，$\check P$ 是负边界极限，设
$$
           B_X(W)=\log\frac{P(e^{\sum h_i\sigma_i})}
                                  {\check P(e^{\sum h_i\sigma_i})}.
$$
第二色以 $u$ 代替 $r$ 得 $B_Y(W)$。则
$$
                  \ell(W)\le\min\{B_X(W),B_Y(W)\}.                    \tag{5}
$$

事实上，令 $K$ 是删去接触 $W$ 的边后实际第一色核在外图上的限制。对每个有限支撑实场 $H$，$P^H$ 与 $K^H$ 是同一实场下的正边界极限及一份 Gibbs 态。因而 $P^H\ge K^H$，由逐点微分可知
$$
             H\longmapsto\log\frac{P(e^{H\cdot\sigma})}
                                         {K(e^{H\cdot\sigma})}
                    \quad\text{逐点递增}.
$$
固定 $W$ 内振幅及第一色符号时，作用到外图的 $H$ 一定满足 $H\le h$。先将 $H$ 换成 $h$，再用 $K\ge\check P$ 与 $h\ge0$，上式至多为 $B_X(W)$。内边权相同，积分回内符号，就给出[折叠所用的比值](fold.md#局部交比) $A\ge e^{-B_X(W)}$。又 $A\le1$，这由正边界对任意外符号的偶矩比较，或从全部内振幅为零时 $A=1$ 和单调性立即得到。于是
$$
          R(W)=\frac{\lambda(AB)}{\lambda(A)\lambda(B)}
                   \ge e^{-B_X(W)} .
$$
第二色相同。这里没有把实际核换成负边界核再去比较有符号场下的指数。

取任何有限 $S\subset V$ 使 $V\setminus S$ 中接触 $\operatorname{supp}h$ 的分量全都有限。按任意顺序读取 $S$，令 $V_j=V\setminus\{i_1,\ldots,i_{j-1}\}$，取
$$
    a_{X,j}=\langle\sigma_{i_j}\rangle^{\rm free}_{V_j,h},\qquad
    b_{X,j}=\langle\sigma_{i_j}\rangle^+_{V_j,0}.
$$
第一项在无穷远取自由边界，第二项不留 $h$，更不在 $W$ 上接线。第二色同理，分离集和读取顺序可分别选择。则
$$
 \boxed{\quad B_c(W)\le4\cosh^2(6\beta)
             \inf_{S,\ {\rm 顺序}}\sum_j a_{c,j} b_{c,j},
             \qquad c=X,Y .\quad}                                    \tag{6}
$$
截在充分大的有限盒内，取另一场 $k$ 为远外正边界的贡献，则 $S$ 是两场的分离集，且 $D\le6\beta$。在 (1) 中取 $w=0$，左侧的一半为 $B_c$ 的有限盒版本。送外盒到无穷，$a$ 的极限由自由图的 Ising 相关不等式，$b$ 的极限由正边界单调性给出。这就证明了 (6)。

### 异态的必要几何条件

若 $\eta\ne\pi$，沿任一确定嵌套穷竭 $W\uparrow\mathbb Z^3$，$Q_{n(W)}\subset W$ 且 $n(W)\to\infty$，由[局部折叠 (4)](fold.md#局部交比)，几乎每个完整样本上对两色同时有
$$
  \liminf_W\frac{\displaystyle\inf_{S,\ {\rm 顺序}}
                          \sum_j a_{c,j} b_{c,j}}
                   {\log(1/m^+_{n(W)})}
                    \ge \frac1{2\cosh^2(6\beta)}.                     \tag{7}
$$
其中 $m^+_n$ 是普通 **XY** 盒中心磁化。分离集可以离开 $W$ 任意远，并按实际外部振幅选取。估计不要求实际边界作用本身受一个角扰动的小量控制。

## 两个端块之间的接线比

对有限图两个分离的全钉扎端块，去掉端点，将其正边贡献写成 $h,k$。若无端块间直接边，零场下两块同号与异号的对数配分比正是 $T/2$。因此[两轴条件信息的整块比较 (4)](../../ising-ii/annulus/split.md#整块交比)中的每个 $\ell_c$ 都可先按 (1) 以相应冻结图中任意中间截面的双向乘积控制，再取振幅平均。与在其中一个端块直接逐点算到另一面的平方和不同，两项现在可以从两个方向同时读出此前删点的效果。本页没有给出三维临界时这些乘积和的一致上界。

# 平面二荷的尖锐指数半径

**研究推导，待复核。** 取[磁链](../tensor/apply.md)的 W、共同分离极限及固定有限 $N\ge3$。令 $P=(X_1+\mathrm i X_2)/\sqrt2$，$D=D_{11-22}+\mathrm i D_{12+21}$ 如[二荷永久式](../frequency/permanent.md)。写 $G_{iy}=G(x_i-y_y)$，两个点表各有 $k$ 个点，全部互异，$G^{[2]}$ 为复制每行、每列一次的矩阵。定义
$$
       C_k=\alpha^{-2k}\left\langle
                   \prod_i D(x_i)\prod_y\bar D(y_y)\right\rangle,\qquad
       R_k=C_k/\operatorname{per}G^{[2]}.
$$
以下 $y$ 作列号，$y_y$ 表示该列的空间点。

## 结论

若分离构形随 $k\to\infty$，点均在同一紧集内，并有某个 $\gamma<1/2$，删去 $o(k)$ 个行号或列号后，剩余矩阵每项均不超过 $k^\gamma$，则
$$
                   \boxed{\qquad 0\le R_k\le e^{o(k)} .\qquad}      \tag{1}
$$
不要求例外点与其他点的最近距离有任何下界。对很稀的矩阵仍只有[逐点粗界 (1)](../frequency/permanent.md#一侧全用磁腿另一侧的二荷阶乘界)的 $R_k\le(2{\rm e})^k$。

在[可积纪录](../polar/moment.md#极限的乘积) $1<\rho<3/2$ 上，取 $v\ge0$ 光滑紧支且不恒零，$H=\sqrt v\,G\sqrt v$。在极限概率律中有
$$
 \boxed{\begin{aligned}
     &\lim_{k\to\infty}
          \left(\frac{\mathbb E|D(v)|^{2k}}{(2k)!}\right)^{1/(2k)}
                                      =\alpha\|H\|_{\rm op},\\
     &\mathbb E e^{uD_{11-22}(v)}<\infty
                    \quad\Longleftrightarrow\quad
                          |u|\alpha\|H\|_{\rm op}<1\qquad(u\in\mathbb R).
 \end{aligned}}                                                     \tag{2}
$$
特别地，这给出[剩余张量](../frequency/residual.md)在一个平面内的实指数矩下界，达到高斯部分本身的极点。没有在非零实倾斜下交换格距极限。

## 同号卫星和双随机缩放

取正数 $u_i,w_y$ 使
$$
                         A_{iy}=u_i G_{iy} w_y
$$
双随机。确实可在双随机矩阵上极小化 $\sum a_{iy}\log(a_{iy}/G_{iy})$。极小点与全正均匀矩阵作小量混合可知没有零项，再用行列和约束的乘子即得。$G$ 在所用紧集的差集上有正下界 $c$，由正 Yukawa 混合。记 $U=\sum_i u_i$，$V=\sum_y w_y$，则 $u_i\le1/(cV)$，$w_y\le1/(cU)$。删去例外行列后，$A$ 的剩余总量至少 $k-o(k)$，故 $k^\gamma UV\ge k-o(k)$。于是 $A$ 在剩余项上至多 $C k^{2\gamma-1}=o(1)$，例外行列的平方和至多 $o(k)$。这满足[双行匹配 (1)](entropy.md)。

把各 $x_i$ 的正磁腿乘 $u_i$，二荷乘 $u_i^2/\alpha$，负侧同用 $w_y$。写 $P_i',D_i',\bar D_y'$ 表示改过单位的读数。用[同号卫星](../frequency/permanent.md#同号卫星)，令
$$
   \left\langle\prod_i(P_i'+t D_i')\,\prod_y\bar D_y'\,
                     \exp\left(z\sum_i P_i'\right)\right\rangle
                          =\sum_{j=0}^k c_j t^j z^{k-j}.             \tag{3}
$$
指数只指辅助正磁腿，先置于互异位置取得分离极限，再分别靠近各 $x_i$。也可在每个 $x_i$ 旁用 $m$ 个不同卫星，因子各为 $1+(z/m)P_i'$，最后送 $m\to\infty$。每阶中含磁腿的块只在正负号间接线，卫星靠拢只需 $G$ 在各正负对的分离连续性。纯二荷块仍在原来互异的点上。因此与原证明一样，各阶段实稳定性给出
$$
                         B_j=c_j/\binom{k}j
                    \quad\text{非负且对数凹}.                         \tag{4}
$$
这也可由一元非正实根的 Newton 不等式取得。

## 读出每个系数

使用[双行匹配](entropy.md)的 $M_I,V_j,V_{j,m},V_j^\circ$。先把所有二荷都作磁 Wick 替换。给定 $I$ 是选择第二行的集合，$(k-j)$ 枚辅助磁腿各自对每个负磁腿的配对权为 $\sum_i A_{iy}=1$。恢复 $M_I$ 中的行因子及卫星排列系数，得到
$$
       B_j^{\rm G}=F_j V_j,\qquad
               F_j=2^{2k}k^{k-j}/(k-j)! .                           \tag{5}
$$
对真正的 $B_j$，逐项把所有含磁腿的连通块先按[磁链 (2)](../tensor/apply.md#结论)展开，它们正是同一高斯配对的全部开链。余下的二荷标签必须正负各 $m$ 个，取它们的**全矩**，为非负数。若余下的点是 $S,T$，就等于该部分高斯配对总权乘 $R_m(S,T)$，缩放因子在此比中消去。每个二荷的两腿带编号，故展开开链与余下全矩时没有额外的阶乘。由此
$$
 \begin{aligned}
       &B_j\ge F_j V_j^\circ,\qquad
       B_k=R_k F_k V_k,\\
       &B_j\le F_j\sum_{m=0}^j
                      V_{j,m}\max_{S,T} R_m(S,T) ,
                       \qquad R_0=1.                                \tag{6}
 \end{aligned}
$$
上界把闭子集外无圈的要求舍去。$V_k=\operatorname{per}(A^{[2]}/2)=e^{-2k+o(k)}$ 由双随机下界和[永久式上界 (3)](entropy.md#永久式的一个上界)直接得到。

## 从两个内点外推到全二荷

令 $\Lambda$ 为满足本页 (1) 条件的所有构形列上 $\limsup k^{-1}\log R_k$ 的上确界与零的较大者，允许 $k$ 只沿子列趋于无穷。粗界给 $\Lambda\le\log(2{\rm e})$。在每个这样的构形列上，任意正占比的方子阵仍满足该条件，必要时稍增 $\gamma$ 并保持小于 $1/2$。故沿原列有
$$
          \max_{S,T}R_m(S,T)\le \exp(m\Lambda+o(k))
                                    \qquad(0\le m\le k)
$$
一致成立。否则取违例子列，$m/k$ 若趋零用粗界即矛盾，有正下界时对子阵用定义。

置 $b(x)=(1-x)(1-\log(1-x))$，$b(1)=0$，$a_k=k(2\log2-2)$。固定
$$
                       0<\eta<\theta<e^{-\Lambda}.
$$
对 $j=\lfloor\theta k\rfloor$，由 (6) 和[闭圈占量 (2)](entropy.md#结论)，
$$
      \log B_j\le a_k+k b(\theta)+o(k).
$$
确实带 $m$ 个被动二荷对的费用至多 $(e^\Lambda j/k)^m$ 乘共同的次指数因子。对 $\lfloor\eta k\rfloor$ 用同一闭圈估计的末行，找到 $l/k\to\eta$ 使
$$
      \log B_l\ge a_k+k b(\eta)-o(k).
$$
若 $B_k=0$ 则 (1) 已得，以下设其为正。由 (4)，
$$
    \log B_k\le\log B_j+
                      \frac{k-j}{j-l}(\log B_j-\log B_l).
$$
减去 $a_k$，用 (6) 的端点等式，除以 $k$ 取上极限再在构形列上取上确界。让 $\eta\uparrow\theta$，得到
$$
            \Lambda\le b(\theta)+(1-\theta)b'(\theta)=1-\theta .
$$
再让 $\theta\uparrow e^{-\Lambda}$，则 $\Lambda\le1-e^{-\Lambda}$，只能 $\Lambda=0$。这证明 (1)。

## 积分时的例外构形

在可积纪录上，由[二荷控制](../polar/moment.md#极限的乘积)及[磁链夹逼 (3)](../tensor/apply.md#结论)，有 $G(x)\lesssim |x|^{-\rho}$ 于单位球内。取 $\rho/3<\gamma<1/2$，先把 $\prod_i v(x_i)v(y_i)$ 归一为各点独立的概率密度。把 $G_{iy}>k^\gamma$ 的行列对连边，令 $m=\lceil k/\sqrt{\log k}\rceil$。若有 $m$ 条互不共端的边，按边集并合，概率至多
$$
         \binom km^2 m!\,(C k^{-3\gamma/\rho})^m
                       \le \exp(-c k\sqrt{\log k}).
$$
因为单条边的距离不超过 $C k^{-\gamma/\rho}$，各对独立。没有这样的匹配时，任一极大匹配的全部端点覆盖所有边，删去不到 $2m$ 个行列号即可用 (1)。这个集合上的 $o(k)$ 一致，否则选出违例列。

在例外事件上使用粗界。取 $q>1$ 使 $2q\rho<3$。永久式的每项对独立点取 $q$ 次矩，按圈分解，圈长为 $l$ 时是核 $G^q$ 在该单点概率空间的 $l$ 次幂迹，至多其 Hilbert–Schmidt 范数的 $l$ 次幂。由 Hölder，例外事件对 $\mathbb E|D(v)|^{2k}/(2k)!$ 的贡献至多 $C^k\exp(-c_q k\sqrt{\log k})$，包括原有窗归一和 $\alpha$。使用[固定阶去对角](../polar/moment.md#极限的乘积)，得到
$$
     \mathbb E|D(v)|^{2k}
          \le e^{o(k)}\mathbb E\left|\alpha\int vP^2\right|^{2k}
                      +(2k)!\exp(-c' k\sqrt{\log k}) .
$$
右侧的 $P^2$ 取 Wick 意义。反向下界不带误差，由[剩余独立性 (1)](../frequency/residual.md#等式)条件于全磁场后用 Jensen 即得。

最后，由平面旋转，复读数 $D(v)$ 和 $\alpha\int vP^2$ 的实部 $2k$ 阶矩都是相应模长矩乘 $4^{-k}\binom{2k}k=e^{o(k)}$。高斯实部有分解
$$
       \tfrac{\alpha}2\sum_i \mu_i(Z_i^2-\widetilde Z_i^2),
$$
$\mu_i$ 为 $H$ 的特征值，全部标准正态独立，$\sum\mu_i^2<\infty$。实指数矩在 $|u|\alpha\|H\|_{\rm op}<1$ 有限，故阶乘归一矩的根上极限至多 $\alpha\|H\|_{\rm op}$。单取最大特征值项用 Jensen 给相同下极限，它的矩母函数为 $(1-u^2\alpha^2\|H\|_{\rm op}^2)^{-1/2}$。这给 (2) 第一行。由偶矩级数和对称性得开区间内收敛，端点及以外由同一条件 Jensen 和单特征值的发散得到 (2) 第二行。

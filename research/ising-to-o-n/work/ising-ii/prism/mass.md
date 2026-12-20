# 中间场的局部代价与归一流

三维最近邻单位球面铁磁，固定 $N\ge5$，$\beta>0$。沿用[同一内场的四图积分](obstacle.md#同一个内场用于全部端场)。两端面 $S,V$ 相距 $n$，横截面有 $A$ 个点，令 $D=A/n$，$B$ 为中间三分之一的全部层。端场 $L=t\mathbf1_S,R=s\mathbf1_V$ 沿 $X$，共同非负内场 $w$ 只放在 $B$。横向二点记 $K$。置
$$
 H=L+R+w,\qquad m=KH,\quad u=KL,\quad v=KR,\quad z=u+v,
 \qquad \gamma=L^{\mathsf T} K R .
$$
用上横线表示对图和端场的外层平均。四图等概率，每张图的端场一半概率取 $(0,0)$，一半在 $[n^{-2},(1+\beta)n^2]^2$ 内按对数坐标均匀选取。因此 $\bar m$ 也计入零端场。写 $\Gamma=\bar\gamma>0$。

本文给出受代价控制的中间场，并证明几项定量必要条件。特别是对[横向流的能量判据](flow.md#零磁化下只需考虑有显著传输的样本)，在先取平均再算能量时，若精确中心异常，就必须有**超过一个对数因子的损失**。本文不把平均后的流等同于单个场上的流。

## 局部质量约束

给定 $b>0$，$\lambda=b/n^2$。可以选择同一个 $w$ 使
$$
                         w_i\bar m_i=\lambda\qquad(i\in B).           \tag{1}
$$
还可同时要求[平均障碍](flow.md#零磁化下只需考虑有显著传输的样本)。确切地说，给 $T\ge0$，有共同的 $w$ 满足
$$
 \begin{split}
       w_i\bar m_i&\ge\lambda,\qquad
        \bar m_i\ge(1+T)\bar z_i,\\
       (w_i\bar m_i-\lambda)(\bar m_i-(1+T)\bar z_i)&=0
                                     \qquad(i\in B).                 \tag{2}
 \end{split}
$$
$T=0$ 时由 $\bar m_i-\bar z_i=\overline{(Kw)_i}>0$ 得 (1)。

证明取这两个不等式的左减右之最小值，按点把 $w_i$ 减去该值后截回 $[0,M]$，在整体立方体上用 Brouwer 定理。零端点第一个差严格负，故不能是不动点的坐标。取 $M$ 充分大时，上端点处 $\bar m_i\to1$ 且 $K_{ii}\to0$，由给定邻居的单点密度直接得到。由 Cauchy 和 $K\ge0$ 逐项，
$z_i\le\sqrt{K_{ii}(L+R)^{\mathsf T}K(L+R)}$，右侧在固定有限图和端场范围内随 $M\to\infty$ 一致趋零。因此另一端点两差严格正，也不能是不动点坐标。这个构造不要求 $M$ 在各图间或在 $n$ 上一致。

由 (2) 得
$$
 \sum_{i\in B} w_i\bar m_i
        \le |B|\lambda+(1+T)\sum_{i\in B}w_i\bar z_i
        \le C_\beta(1+T+b)D.                                        \tag{3}
$$
末步将 $B$ 整体视为一个端口，角速度在 $B$ 为一、两原端为零，中间线性插值，用[角容量](obstacle.md#同一个内场用于全部端场)。对纯 (1)，(3) 左侧恰为 $|B|\lambda$。令 $C_{n,p}$ 为原自由柱与长度 $p$ 的两侧延伸给出的对数交比。由四个零端场原子及压强凸性，按[四图积分 (6)](obstacle.md#障碍场的存在和总压强代价)，
$$
        0\le C_{n,p}\le C_{N,\beta}
        \left[(1+T+b)D+\log^2(2n)\,\Gamma\right].                    \tag{4}
$$

## 层上的响应与角流量

令 $k$ 编号横层，沿竖向从 $0$ 到 $n$。定义从左向右、从右向左的剩余流
$$
 F_k=\Gamma+\sum_{i\in B:\ k(i)>k} w_i\bar u_i,\qquad
 G_k=\Gamma+\sum_{i\in B:\ k(i)\le k} w_i\bar v_i .
$$
对于 $0\le k<n$，这分别为[两个横向分量的流](flow.md#二阶支配)在源对 $(L,H)$ 和 $(H,R)$ 下越过第 $k$ 与 $k+1$ 层之间的平均净流。各自都是以从左向右为正。由角容量，$\Gamma\le F_k,G_k\le C_\beta D$，因为 $w$ 离两端都有与 $n$ 同阶的距离。

对 $B$ 中一层 $k$，置
$$
      p_k=\frac{\sum_{k(i)=k}\bar u_i/\bar m_i}{F_{k-1}},
      \qquad q_k=\frac{\sum_{k(i)=k}\bar v_i/\bar m_i}{G_k}.
$$
从 (2) 和精确的层间散度得到
$$
 \lambda\sum_{k\text{ 在 } B}p_k
 \le\sum_k\frac{F_{k-1}-F_k}{F_{k-1}}
 \le\log\frac{C_\beta D}{\Gamma},
 \qquad
 \lambda\sum_{k\text{ 在 } B}q_k\le\log\frac{C_\beta D}{\Gamma}.        \tag{5}
$$
对于 (1)，第一步逐层取等。因此不丢失入口容量的指数界为
$$
       \Gamma\le C_\beta D\,
      \exp\left[-\frac b{n^2}\max\Big(\sum_k p_k,\sum_k q_k\Big)\right].
                                                                         \tag{6}
$$
这里指数中的和仍须估计。与[按场磁比的衰减](../../embedding/association/damping.md#柱上保留端部容量)不同，本式的代价恰按 $w_i\bar m_i$ 给出，不要求端场样本逐一满足磁化上限。

取 $b=(\log(2n))^a$，$0<a<1$，$T=o(\log n)$。若在 $\Gamma\gtrsim D/\log(2n)$ 的部分能证明
$$
          \frac{(\log n)^a}{n^2\log\log n}
           \sum_k(p_k+q_k)\longrightarrow\infty ,
$$
便与 (5) 矛盾。只需对固定截面上足够大的任意延伸长度下选到的解作此证明。另一种充分条件是直接证明 $\Gamma\le C D\,e^{-c\sqrt b}$。该指数界对应衰减距离 $n\sqrt\lambda$，尚未由 (5) 得到。

还有一个与纵向场位置逐点对应的必要条件。记 $J_i$ 为源对 $(L,H)$ 在 $i$ 到其正向纵邻点的平均流，即层和等于 $F_{k(i)}$。令
$$
     R_k=\frac1{F_{k-1}}\sum_{k(i)=k}\frac{J_i^2\bar m_i}{\bar u_i}.
$$
Cauchy 给 $\sqrt{p_k R_k}\ge F_k/F_{k-1}$。设 $r$ 是 $B$ 中的层数，$h=\log(C_\beta D/\Gamma)$，则
$$
           \sum_k R_k\ge
              \frac{b(r-h)_+^2}{n^2 h}.                               \tag{7}
$$
将 $C_\beta$ 稍增可令 $h>0$。事实上 $\sum F_k/F_{k-1}\ge r-h$，求和后用 (5) 即得。显著传输时 (7) 的下界至少为 $c b/\log\log n$。右侧源有同样的必要条件。

## 零磁化时的平均流能量

设 $m_*=0$，截面各边与 $n$ 同阶。若普通居中自由柱的某个局部聚点不沿柱方向平移不变，则存在一列 $n$、任意充分大的相应延伸长度和同一内场，满足
$$
   \boxed{\qquad \Gamma\ge cD/\log(2n),\qquad
        \sum_{i\in B}\bar z_i^2=o(n^2\Gamma/\log(2n)).
   \qquad}                                                            \tag{8}
$$
其中 $b=(\log(2n))^a$ 可预先选定，$0<a<1$，$w$ 满足 (2)，$T=o(\log n)$。

事实上令 $\epsilon_n$ 为在 $T,b\le\log(2n)$ 和任意延伸长度下，所有 (2) 的解中 $|B|^{-1}\sum_{i\in B}\overline{m_i^2}$ 的上确界。则 $\epsilon_n\to0$。由 (3) 和 $m_i\ge c_\beta w_i/(1+w_i)$，在均匀根下任何固定邻域内的内场都依概率趋零。再对端场样本混合，局部聚点都是平移不变零场 Gibbs 态。其磁化为零，由 $0\le m_i^2\le m_i$ 可得结论，详见[显著传输](flow.md#零磁化下只需考虑有显著传输的样本)。

取
$$
          T=\max(\epsilon_n^{1/4}\log(2n),\sqrt{\log(2n)}).
$$
由平均障碍，
$$
        \sum_B\bar z_i^2\le |B|\epsilon_n/(1+T)^2
                       =o(An/\log^2(2n)).
$$
另一方面由[半步采样](sampling.md#临界常数)，如果中心平移失败，沿子列有 $q_n\ge cD\log(2n)$，此处取 $n$ 为原柱半长。再按[延伸交比](../center.md#两面加场和自由端的交比)取任意充分大的有限延伸，仍有 $C_{n,p}\ge(c/2)D\log(2n)$，故 (4) 迫使 (8) 的第一式成立。这也给出第二式的所述写法。

记 $I_{ij}$ 为源对 $(L,R)$ 的横向流，$\mathcal V$ 为 $B$ 内从左到右的全部纵边。对每个截面 $k$ 任选一组非负权 $d_{ij}$ 支在该截面的这些边上，满足
$\sum_{k(i)=k}d_{ij}\ge\Gamma$。由 Cauchy
$$
    (r-1)^2\Gamma^2
          \le \left(\sum_{ij\in\mathcal V}
                      \frac{d_{ij}^2}{\bar z_i\bar z_j}\right)
             \sum_{i\in B}\bar z_i^2 .
$$
特别可以取 $d_{ij}=(\bar I_{ij})_+$，故
$$
    \boxed{\qquad
       \frac1{\Gamma\log(2n)}
       \sum_{ij\in\mathcal V}
                      \frac{(\bar I_{ij})_+^2}{\bar z_i\bar z_j}
               \longrightarrow\infty .
    \qquad}                                                           \tag{9}
$$
也允许任意重新铺开的单位流乘 $\Gamma$。例如在 $B$ 上给各边赋电导 $\bar z_i\bar z_j$，两端各自接线，令 $\mathcal R$ 为有效电阻。任何单位流每层净流为一，故上面的论证还给
$\Gamma\mathcal R/\log(2n)\to\infty$。

这里分母是**先在端场样本中取平均的两项的乘积**。若要改用单个样本，有如下充分条件。对所有显著传输的列若能选到 (2) 使
$$
  \sum_{i\in B}\overline{z_i^2}\le C\sum_{i\in B}\bar z_i^2 ,
$$
则如[单样本抽取](flow.md#零磁化下只需考虑有显著传输的样本)按 $\gamma$ 加权，保留 $\gamma\ge\Gamma/2$ 的部分即可取到 $\sum_i z_i^2=o(n^2\gamma/\log n)$ 的单个样本。这一二阶比较没有从平均障碍得到。

以上各式给出了使精确中心判据成立所需的几个检验，并未在临界温度排除 (8) 或 (9)。

## 单向偏差与势差

(9) 还有一个允许补偿的版本。令 $c_{ij}=\bar z_i\bar z_j$。在 $B$ 内对全部邻边的**两个方向**求和，记 $p$ 为 $B$ 上任意实函数，$[a]_+=\max(0,a)$。保留 $p$ 的可选性时，只对平均净流为正的边求和。对 (8) 的异常序列和任意固定 $C$，
$$
 \boxed{\qquad
   \inf_{\operatorname{osc}p\le C\log(2n)}
   \frac1{\Gamma\log(2n)}
   \sum_{ij:\,\bar I_{ij}>0}
   \frac{[\bar I_{ij}-c_{ij}(p_i-p_j)]_+^2}{c_{ij}}
        \longrightarrow\infty .
 \qquad}                                                              \tag{10}
$$
特别可取 $p_i=\beta\bar u_i/\bar z_i$，此时被扣除的流是
$\beta(\bar u_i\bar v_j-\bar u_j\bar v_i)$。这个检验只涉及实际净流方向上的过量。若在某组解上有相反的 $O(\Gamma\log n)$ 上界，就排除该异常序列。

证明时将 $B$ 的最左和最右两层分别接线。$\bar I$ 的散度在两端为 $\Gamma,-\Gamma$，其余为零。沿正边作有限的路径与圈分解，去掉圈，再把路径还原到接线前。得有向非负流 $0\le a_{ij}\le[\bar I_{ij}]_+$，其每条路径都从最左层到最右层，权重总和为 $\Gamma$。因此
$$
  \sum a_{ij}(p_i-p_j)\le\Gamma\operatorname{osc}p,\qquad
  E:=\sum a_{ij}^2/c_{ij}\ge \frac{(r-1)^2\Gamma^2}{\sum_B\bar z_i^2}.
$$
后式只保留正向纵边并用每层越过的正向量至少为 $\Gamma$。以 $V(p)$ 记 (10) 中的和，则
$$
        E\le\sum a_{ij}\bar I_{ij}/c_{ij}
           \le \Gamma\operatorname{osc}p+\sqrt{E V(p)} .
$$
由 (8) 有 $E/(\Gamma\log(2n))\to\infty$，即得 (10)。

同一结论也允许先按端场样本留下一个子事件 $\mathcal A$，只要
$\mathbb E[\gamma\mathbf1_{\mathcal A}]\ge c\Gamma$。在式中把各平均流、$\bar u,\bar v,\bar z$ 全部换成乘 $\mathbf1_{\mathcal A}$ 后的未归一平均。因为 $z\ge0$，(8) 中的平方和只会缩小，剩余证明保持不变。取 $\mathcal A=\{\gamma\ge\Gamma/2\}$ 就可以完全排除传输量较小的样本。

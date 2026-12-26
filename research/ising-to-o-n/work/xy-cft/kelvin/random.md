# 保留正窗同时压低每一点的入图概率

**研究推导，待复核。** 与[任意加权板](weighted.md)相同，取三维自由 XY 的 $\beta_\chi$ 零场态。$G$ 为全格复二点，$G^D$ 是集合 $D$ 的诱导子图上重算的自由二点，补零至外部。$Q_R=[-R,R]^3\cap\mathbb Z^3$，$X_R=\sum_{Q_R}G(0,x)$，$a_R=X_R/R^3$。以下给出不必事先指定保留量权重的形式，兼有补图内的响应。

## 一张补图的势

固定 $L$，$0\le w\le R^{-3}$ 支于 $Q_{LR}$。给定有限支撑的概率表 $u$、有限集 $S$ 及 $\varepsilon>0$。可在同一充分大的有限盒 $B$ 内取随机分区 $D,E=B\setminus D$，使得每份实现都有
$$
      G(w,w)-G^D(w,w)\le C_L\varepsilon a_R ,
                                                                    \tag{1}
$$
且每个 $x\in S$ 同时满足
$$
 \boxed{\qquad
     G(u,x)\Pr(x\in D)
       \ \le\ \mathbb E[G(u,x)-G^E(u,x)]
       \ \le\ C_L a_R/\varepsilon .
       \qquad}                                                       \tag{2}
$$
第一式也保持 $w$ 以下的任意两个非负窗。可以在任意给定有限多个 $S_j$ 上指定概率表 $u_j$，取 $u=\sum\theta_j u_j$ 及 $S=\bigcup S_j$，其中 $\theta_j>0$ 且和为一。此时将 (2) 中的 $u$ 换成每个 $u_j$，右侧多乘 $\theta_j^{-1}$。

为证 (1)–(2)，先把 $B$ 取到对 $w,u,S$ 的联合支撑上任意概率 $p$ 都有
$$
   \big|(G-G^B)(w-h,w-h)\big|\le\varepsilon a_R,\qquad
                     h=\varepsilon(u+p)/2 .
$$
这只需有限多点对的自由穷竭。由[有号分区 (2)](bond.md)，存在一个分区满足
$$
  [G(w,w)-G^D(w,w)] + [G(h,h)-G^E(h,h)]
          \le 2G(w,h)+\varepsilon a_R
          \le C_L\varepsilon a_R .
$$
最后一步用 $G(w,x)\lesssim_L a_R$。两项均非负，且第二项由逐点非负性至少为 $\varepsilon^2(G-G^E)(u,p)/2$。因此对 $S$ 上任意概率 $p$，都可在满足 (1) 的分区中找到一份使
$$
           \sum_{x\in S}p_x[G(u,x)-G^E(u,x)]\le 2 C_L a_R/\varepsilon .
$$
按有限矩阵博弈的极小极大定理即可同时控制全部坐标。也可直接分离由这些分区的损失表生成的凸包与逐坐标不超过上述界的闭凸集。若不相交，分离超平面的法向系数必须可取为非负且不全零，归一后将给出矛盾的 $p$。再用 $G^E(u,x)=0$ 于 $D$ 即得 (2)。

## 正容量

对非空有限 $S$ 置
$$
 C_+(S)^{-1}=\min_{p\text{ 为 }S\text{ 上概率}}G(p,p),
 \qquad C_+(\varnothing)=0 .
$$
取极小概率 $u$，向各 $\delta_x$ 的单边导数给 $G(u,x)\ge C_+(S)^{-1}$ 于整个 $S$，包括 $u$ 权为零的点。于是
$$
      \Pr(x\in D)\le \min\{1,C_L a_R C_+(S)/\varepsilon\}
                     \qquad (x\in S).
                                                                    \tag{3}
$$
这不需在 $S$ 外使用极大值原理。特别，[任意加权板 (1)](weighted.md)中的 $b_j$ 可以逐项换成 $C_+(S_j)$。确实取
$\theta_j\propto\sqrt{m_j C_+(S_j)}$，在上述多表结论中对输入表 $\rho_j$ 求和再选一份实现即得。也可直接把该页证明中的 $u_j$ 换成极小概率。两种选择可逐板取小。

若 $S$ 为长宽 $O_L(R)$ 的平板，厚度 $d$，取两长边增厚 $2R$ 后的板上均匀 $u$。对 $1\le d\le R/8$，在 $x\in S$ 处取切向一范数为 $j$ 的邻点，用全部 $d$ 层，得
$$
        G(u,x)\gtrsim_L R^{-2}
                  \sum_{2d\le j\le R} j g(2j),\qquad
                      g(n)=G(0,ne_1).
$$
所以 (2) 可以用整段切向壳和作分母。对面上一层，补入近邻得到
$$
       \sup_{x\in S}\Pr(x\in D)\lesssim_L
            \frac{X_R/R}{\varepsilon\sum_{\ell\le R}^{\rm dyad} X_\ell/\ell}.
                                                                    \tag{4}
$$
这里用轴向比较 $X_\ell\lesssim 1+\sum_{j\le\ell} j^2g(j)$，交换二进和后只余 $1+\sum_{j\le R}jg(j)$，再由轴值递减性作固定倍率换元即可。

## 给定随机板再选分区

例如在有限辅助盒中先抽外部资料 $\omega$，由它确定有限个 $S_j$ 及非负表 $\rho_j$，支撑限制在一个确定的有限集合内。假设对每份资料及**每个**有限 $D$ 都有
$$
       G^D(w_+,w_-)/a_R\le b(\omega)+\sum_j\rho_j(D),
            \qquad 0\le w_+,w_-\le w .
$$
则写 $m_j=\rho_j(S_j)$，有
$$
 \boxed{\qquad
   G(w_+,w_-)/a_R
      \le\mathbb E b+C_L\sqrt{a_R}
                       \sum_j\sqrt{\mathbb E m_j\,\mathbb E C_+(S_j)} .
       \qquad}                                                      \tag{5}
$$
事实上给定资料逐次用容量版本的加权板，一份实现便给出左侧至多
$b+C_L[\varepsilon+(a_R/\varepsilon)(\sum_j\sqrt{m_j C_+(S_j)})^2]$。逐样本优化 $\varepsilon$ 后只对数值不等式取期望，再用 Cauchy 即得，不需选择可测的分区。若所有表事先取了平均，上界则只对那些确定表的支撑使用容量。单独对每个固定 $D$ 成立的平均上界不能用来代入事后选的 $D$。

(3) 没有断言同时删去 $S$ 的全部点，也未将入图概率上界变成真实普通桥的命中上界。要由 (4) 排除 $X_R/R$ 相对较小的尺度，还需要控制补图有这样高的平面响应时，正窗在 $D$ 内能否保有原来的跨面二点。

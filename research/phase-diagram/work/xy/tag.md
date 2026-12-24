# 同点多枚标记与不同位置的圈相遇

研究推导，待复核。沿用[每条闭迹至多一个时间标记](../erosion/mark.md)的有限零场 XY 图、平方半径 $r_i>0$、配分 $Z(r)$、$B_{ij}=J_{ij}/2$、$M=\operatorname{diag}(t)-B$、$R=M^{-1}$ 和对角参数 $z_i\ge0$。以下对同一生成函数
$$
              \mathcal L F_z=\frac{\exp(\sum_i z_i R_{ii})}{\det M}
$$
给出另一个读法。这次在每条真实闭迹上可以放很多标记，但所有标记必须来自**同一个点**。这个条件在原来的闭迹表上判定。

## 放置标记

按原真空有向流作均匀入出配对，在每点 $i$ 的各份访问和一个余量上将 $r_i$ 作参数全一的 Dirichlet 分拆。给定图、配对和分拆，在每个点独立放 $k_i$ 枚带标号的标记，每枚独立按该点各份时间除以 $r_i$ 的概率选取一次访问或余量。落在余量上的标记不进入任何圈。设 $\mathcal E$ 是没有任何一条闭迹同时收到两个不同点的标记，记
$$
                  W_r(k)=\Pr_r(\mathcal E\mid k).
$$
则
$$
   \boxed{\qquad
    \frac{F_z(r)}{Z(r)}
            =\sum_{k\ge0} W_r(k)\prod_i\frac{(z_i r_i)^{k_i}}{(k_i!)^2},
       \qquad
    \frac{F_z(r)}{Z(r)\prod_i I_0(2\sqrt{z_i r_i})}
            =\Pr_r(\mathcal E).
    \qquad}                                                         \tag{1}
$$
第二个式子先各点独立按相应的 Bessel 权取 $k_i$。特别地，$W_r(k)$ 对每个坐标不增，单点支撑时恒为一。右边的通过概率对各 $z_i$ 也不增。若把[原标记展开](../erosion/mark.md#生成式和剩余半径)中的各点根数作为随机整数表，它的联合律正是这里独立的 $k_i$ 在给定 $\mathcal E$ 后的律，故受未条件化的独立表随机支配。最后一步用乘积律的正关联和 $W_r(k)$ 的单调性。

在该文标记后剩下的表 $s$ 上写 $A_{ab}(s)=\sqrt{s_a s_b}G^s_{ab}$，其中 $G^s$ 是余图点积。对原图另取 $a,b$ 间普通开迹和所有闭迹，开迹归一化为概率，给每点分时间时计入开迹访问，随后同样放标记。记 $\mathcal E_{ab}$ 为所有闭迹满足 $\mathcal E$ 的要求且开迹完全不收标记。对 $G^r_{ab}>0$，
$$
      \boxed{\qquad
          \frac{\mathbb E_z A_{ab}(s)}{\sqrt{r_a r_b}\,G^r_{ab}}
                    =\frac{\Pr_r^{ab}(\mathcal E_{ab})}
                                  {\Pr_r(\mathcal E)} .
       \qquad}                                                       \tag{2}
$$
本式分子、分母使用同一组独立的 $k_i$ 先验。右边至多为一，由左边逐表的 Ginibre 即知。$a=b$ 时也成立，把两枚指定的外腿保留。

## 还原到外腿

在点 $i$ 添 $k_i$ 对新外腿，每对一入一出。每点角因子 $u_i^{k_i}\bar u_i^{k_i}=1$，故不改变原始箭头律。在均匀配对以后把每对新外腿的两端按标号临时接起来，将这些标号从原有箭头之间的有序表中去掉，并舍去完全由新标号组成的圈。余下配对均匀。

具体地，固定某点原有的 $m$ 个配对段，允许其中有两枚普通开迹的原外腿涉及的段。在各段的前后两端之间插入标号的有序列表，未插的标号在本点任意作一个置换。固定这 $m$ 个列表的长度和未插标号数，和为 $k_i$，实现数恰为 $k_i!$。因此这 $m+1$ 个数在全部弱分拆上均匀，正是按上述 Dirichlet 份额独立放标记后的分布。这也直接证明删完标号后的原配对仍然均匀。

暂接的腿全拆开以后，每个新外腿若只许通往来自同一点的新外腿，就等价于 $\mathcal E$，有开迹时等价于 $\mathcal E_{ab}$ 且原外腿相连。确实沿任意一圈按次序读相邻标号，若每一对都同点，则整圈都同点。没有其它标号的开迹必须直接贯穿，两外端重合时也如此。

固定外腿配对。每一条指定的有向段在平方半径 Laplace 变换中给一个 $R_{ij}$，未用部分给 $1/\det M$，见[完整路的变换](../inequality/erase.md#完整路与擦圈)。也可直接将余下各点的单纯形积分乘全体访问和空位的密度，约去均匀配对的阶乘。每点的新外腿各有 $k_i!$ 种同点接法。于是
$$
 \begin{aligned}
   \mathcal L\Big[Z(r) W_r(k)\prod_i r_i^{k_i}\Big]
             &=\frac{\prod_i k_i! R_{ii}^{k_i}}{\det M},\\
   \mathcal L\Big[Z(r) A_{ab}(r)
             \Pr_r^{ab}(\mathcal E_{ab}\mid k)\prod_i r_i^{k_i}\Big]
             &=R_{ab}\frac{\prod_i k_i! R_{ii}^{k_i}}{\det M}.
 \end{aligned}
$$
乘 $\prod_i z_i^{k_i}/(k_i!)^2$ 求和即证两式，第二行用原标记展开的
$\mathcal L[F_z\,\mathbb E_z A_{ab}(s)]=R_{ab}\mathcal L F_z$。每个固定 $k$ 都可按边次数逐项反变换，不要求从几乎处处的等式直接取指定半径。

## 一点和两点

固定 $k$，只要 $k_i=0$，便有
$$
     \frac{W_r(k+\delta_i)}{W_r(k)}
         = \mathbb E_{z}\left[\left.\frac{s_i}{r_i}\right|
                                      \text{原标记展开的根数表是 } k\right] .
                                                                        \tag{3}
$$
对任意 $k$，右边应等于左边再除以 $k_i+1$。这是因为 $A_{ii}(s)=s_i$，将上节两个变换相除前先保留阶乘即可。条件概率为零时按系数的归一化律读。$W_r(k)>0$，因为所有标记均落在余量上有正概率。

对 $i\ne j$，
$$
        W_r(\delta_i+\delta_j)=1-\tfrac12 K^r_{ij},\qquad
        1-W_r(k)\le \tfrac12\sum_{i<j} k_i k_j K^r_{ij},             \tag{4}
$$
其中 $K^r$ 是原图同点二荷的二点。两枚外腿对各自同点接线给 $R_{ii}R_{jj}$，另一种接法给 $R_{ij}^2$，后者的反变换正是 $Z(r) r_i r_j K^r_{ij}/2$。一般情形对不同位置的两枚标号取并即可。

单点 $i$ 置参数 $z$，其它为零。令 $J$ 服从 $\Pr(J=l)\propto (z r_i)^l/(l!)^2$。则
$$
 \boxed{\qquad
        \mathbb E_z A_{ab}(s)
         = A_{ab}(r)-\left(1-\mathbb E\frac1{J+1}\right)
             \sqrt{r_a r_b}\,\langle u_i^2\bar u_a\bar u_b\rangle_r .
 \qquad}                                                            \tag{5}
$$
事实上只有开迹不能收到这个点的标记。普通开迹命中 $i$ 后，在该点占有的时间比例在 $[0,1]$ 上均匀，故避开 $l$ 枚标记的概率是 $1/(l+1)$。这由[在一点最后配对](../../../ising-to-o-n/work/xy-threshold/erasure/pairing.md#命中与该点耗时)的排列论证得到，$i$ 是原外端时也可先把该点涉及原外腿的两段接成一条指定段。命中率为该三点除以 $G^r_{ab}$，见[普通链的时间矩](../../../ising-to-o-n/work/embedding/association/harmonic-bridge.md#保留两根普通腿)。也可不使用命中论证，直接对第一节的两个变换在 $t_i$ 上作 Schur 消元。写 $w=t_i-c$，则 $R_{ii}=1/w$，$\det M=w\det M_{\setminus i}$，$R_{ab}=U+V/w$，其中 $c,U,V$ 不读 $t_i$。将 $R_{ab}/w$ 乘 $l!/w^l$ 后反变换并除以 $r_i^l$，第一项不变，第二项除以 $l+1$。第二项在原图上是 $Z(r)H_i(a,b)/r_i$，因为 $V/w^2=R_{ai}R_{ib}$，需乘回 $1/\det M$ 再按[两段的变换 (1)](../erosion/mark.md#生成式和剩余半径)反变换。于是也得到 (5)。

最后取任意固定点集 $D$，使 $D$ 上每个 $z_i\to\infty$，其它点保持零。在 (1) 右端得到没有一条原闭迹访问 $D$ 中两个不同点的概率。确实给定有限图的箭头和时间，每个被访问的正时间份额终会收到标记，余量始终不参加。分母所述概率为正，至少包括零箭头表。因此 (2) 也可取极限，在其分子另要求原开迹不访问 $D$。这一限制是在原来的闭迹上逐圈判断，并未换成要求整张无向图的每个连通分量至多访问一个点。

## 任意多次标记的成对费用

对 $i\ne j$ 及正整数 $k,l$，令 $X,Y$ 是单位自旋的两个固定正交分量。有
$$
   \boxed{\begin{aligned}
 W_r(k\delta_i+l\delta_j)
        &=\frac{\langle X_i^{2k}Y_j^{2l}\rangle_r}
                {\langle X_i^{2k}\rangle_r\langle Y_j^{2l}\rangle_r},\\
        \tfrac12 K^r_{ij}
        &\le 1-W_r(k\delta_i+l\delta_j)\le 2 K^r_{ij}.
   \end{aligned}}                                                    \tag{6}
$$
第一式直接由两根独立实轴的高斯变换。将分子乘 $Z(r)r_i^k r_j^l$ 后，变换为 $(1/2)_k(1/2)_l R_{ii}^k R_{jj}^l/\det M$，其中 $(a)_k$ 为上升阶乘。两个单点矩为 $(1/2)_k/k!$ 和 $(1/2)_l/l!$，故与上述 $W$ 相同。把两处分量的偶次幂展开再用总荷为零，得到
$$
     W_r(k\delta_i+l\delta_j)
      =1+2\sum_{d=1}^{\min(k,l)}(-1)^d
          \frac{\binom{2k}{k-d}}{\binom{2k}{k}}
          \frac{\binom{2l}{l-d}}{\binom{2l}{l}}
                       \langle u_i^{2d}\bar u_j^{2d}\rangle_r .
$$
各项绝对值不增，因为角荷矩沿同一方向对数凹。故 $1-W$ 至多为首项绝对值。下界由单调性和 (4) 即得。令 $k,l\to\infty$，这也证明
$$
           \Pr_r(\text{有一条闭迹访问 }i,j)\le 2K^r_{ij}.
$$
左边的补事件概率恰为原旋转对称角差相对于均匀先验的密度在 $\pi/2$ 的取值。可以由连续密度下归一化的偶次幂集中，或角差密度的 Fourier 展开看出。

还有逐次加入一个位置的估计。对任意 $k$ 及 $i\notin D=\operatorname{supp}(k)$、任意正整数 $l$，
$$
 \boxed{\quad
        1-\frac{W_r(k+l\delta_i)}{W_r(k)}
                       \le 2\sum_{j\in D}K^r_{ij}.
 \quad}                                                            \tag{7}
$$
给定根数 $k$，按原标记展开抽取每点相应条数的有根闭路及其时长。新的 $l$ 条根在 $i$ 的闭路，只须在余图中另抽。把它们先相加，由单点的 $W=1$，有
$$
             \frac{W_r(k+l\delta_i)}{W_r(k)}
                       =\mathbb E_k (s_i/r_i)^l .
$$
因此左边至多是旧闭路中有一路访问 $i$ 的概率。对每个 $j\in D$，给定根不在 $j$ 的全部旧闭路。根在 $j$ 的这一组在当前图 $r'$ 上服从单点固定根数的律，因为剩余时间的配分为各条路共用。该组至少一路访问 $i$ 的概率至多 $2K^{r'}_{ij}$，由同一公式只用 $j$ 作旧位置再令 $l$ 趋于无穷即可。用 Ginibre 放大至 $2K^r_{ij}$ 再取并，证得 (7)。若 $l=1$，按 (4) 同样的 Fourier 公式和上面单点 $W$ 比值的条件计算，还可直接对总消耗相加，得到
$$
             1-\frac{W_r(k+\delta_i)}{W_r(k)}
                    \le \sum_{j\in D}\frac{k_j}{k_j+1}K^r_{ij}.
$$
这一版对其它点的标记数也不需要取上界。

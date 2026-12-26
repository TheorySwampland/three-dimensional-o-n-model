# 从一个小角规范延拓到所有细层

**研究推导，待复核。** 本页用于[局部热插入的条件平均](interior.md)。在一条 GG 实际历史的内部，已知高度 $H$ 在一张大立方盒内有小的实键角提升，而 $j>H$ 的各细层只有局部面角界。以下说明可在各层同时得到整盒的小提升。损失的边带厚度按物理长度为 $O(a_H)$，与盒子大小无关。

## 一步的链映射

细格步长暂记一，粗格步长为五。记 $d$ 为未除格距的外差分，$\mathcal A$ 在 $k$ 形式上对 $5^3$ 个偏置 $u\in\{0,1,2,3,4\}^3$ 平均，各偏置使用相应粗胞内 $5^k$ 枚细胞的有向和。它与 $d$ 交换。在 $k=1,2$ 时，分别是[五步直线与长方面的偏移平均](../diagonal/projection.md#有限环面)，此处不另作能量归一化。对不存在跨主支的实际曲率，
$$
                      \mathcal A F_{\rm fine}=F_{\rm coarse},
\tag{1}
$$
其中 $F$ 表主值面角，已乘回格点电荷。见[逐步小角等式](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperNtAvg.lean#L25-L68)。

存在从粗格到细格的局部延拓 $\mathcal E$ 及细格同伦算子 $K$，具有
$$
    d\mathcal E=\mathcal E d,\qquad
    \|\mathcal E u\|_\infty\le5^{-k}\|u\|_\infty,\qquad
       I-\mathcal E\mathcal A=d K+K d,\qquad
           \|K\|_{\infty\to\infty}\le C .
\tag{2}
$$
所有作用范围为绝对常数。以下给出具体构造。

在一维，粗站 $m$ 在细格坐标 $5m$。$\mathcal E$ 在零形式上取各五步段的线性插值，一形式上把每个粗边值平均分到五条边。先令 $\mathcal A_0$ 取无偏移的粗站抽样及五步和。定义 $K_0$ 将一形式 $v$ 送到
$$
       (K_0 v)(5m+j)
          =\sum_{s=0}^{j-1}v(5m+s)-\frac j5\sum_{s=0}^4 v(5m+s),
                         \qquad 0\le j\le4 .
$$
这里把有向边记在起点，$K_0$ 在零形式上取零。对站函数作差后代入，或对上式取一次外差分，即得
$I-\mathcal E\mathcal A_0=d K_0+K_0 d$。再令 $\tau_j$ 为平移 $j$ 格，将 $L_j v(x)=\sum_{s=0}^{j-1}v(x+s)$，它给 $\tau_j-I=dL_j+L_j d$。所以平均偏置 $\mathcal A=\mathcal A_0(\sum_{j=0}^4\tau_j)/5$ 时，取
$K_0-\mathcal E\mathcal A_0(\sum L_j)/5$ 即得 (2)。

三维用这三个一维复形的张量积。把 $P_i=\mathcal E_i\mathcal A_i$，令 $K=K_1+P_1 K_2+P_1P_2K_3$，其中 $K_i$ 作用在第 $i$ 个因子前带先前因子总次数的奇偶号。于是 $dK+Kd$ 的混合项相消，只剩
$(I-P_1)+P_1(I-P_2)+P_1P_2(I-P_3)$。各形式分量的 $\mathcal E$ 在其有向轴上平均分配，在其余轴上凸插值，故有 (2) 的范数。

## 逐层的应用

设在高度 $j$ 的格盒内已选取 $A_j$，$d A_j=F_j$。若 $F_{j+1}$ 各面足够小，则 $d F_{j+1}=0$，因为每个闭三胞的相位给 $2\pi$ 的整数倍且六面和的模严格小于 $2\pi$。令
$$
             A_{j+1}=\mathcal E A_j+K F_{j+1}.
$$
由 (1)–(2) 有
$$
     d A_{j+1}=F_{j+1},\qquad
     \|A_{j+1}\|_\infty\le\tfrac15\|A_j\|_\infty+C\|F_{j+1}\|_\infty .
\tag{3}
$$
在单连通格盒内，$e^{i A_{j+1}}$ 与真实圆周键表之比是零曲率圆周表，沿路径可积出站点规范。故可将真实标量也转入这套规范，不改变模长。不同层的这些站点规范不要求按块复制。

在[活动标签的窗口](../diagonal/history.md#全部窗口内的小参考场)中，凡本处需要的半径 $r_j$ 球都不遇深区，则
$$
           \|F_j\|_\infty\le C g_j(1+\ell_j)^9,\qquad
           g_j|z_j(x)|\le C(a_j+\sqrt{g_j}(1+\ell_j)^9).
$$
这里 $a_j=d5^{-j}$，$g_j=e\sqrt{a_j}$，$\ell_j=-\log g_j$。若高度 $H$ 有 $\|A_H\|_\infty\le Cg_H(1+\ell_H)^9$，则在后续高度亦有
$$
               \|A_j\|_\infty\le C' g_j(1+\ell_j)^9.
\tag{4}
$$
这是因 (3) 的齐次因子 $1/5$ 小于 $g_{j+1}/g_j=1/\sqrt5$。每步舍掉一个固定细步数的边带，物理宽度几何可和。若还须保留局部比较所需的 $C r_j$ 余地，再舍去 $O(a_H(1+\ell_H))$ 即可。此构造用的是实际小面角及其粗细等式，避免在边长随 $H$ 增长的盒上直接用径向树累加所有面角。

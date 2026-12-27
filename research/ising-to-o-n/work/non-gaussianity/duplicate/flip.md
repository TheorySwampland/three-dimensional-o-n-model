# 不固定旁轴时，在一套完整方向上只交换一块的磁平方

**研究推导，待复核。** 取[磁极点](../arrival/polemode.md)的有限图列，$N=3,4$，两块维数 $1\le p,q\le2$，$p+q=N$，此处不留旁轴。取两份独立增边图。下面在同一份合并资料上构造两批赋号，各自都服从原双样本的精确分布。在极限中，$X$ 块的两个磁平方被交换，$Y$ 块的两个磁平方不动。可以保持第一套完整定向。这个结论使用所有固定奇次联合矩，不只用磁四阶亏损。

## 方向空间的奇次矩

沿用[虚边的正核](polegram.md#有限图的三份正核)中的 $\mathcal C,u,v,\epsilon,P,Q,D$。特别，$\mathcal C$ 给出合并边表、无序振幅对、各点激活表及相对定向。$u,v$ 在给定这些资料后独立同律。无激活点各自加的独立号也在相应样本内。记
$$
      Z_X(v)=\sqrt\epsilon\,(v_e)_{e\ {\rm 为}\ X\ {\rm 虚边}},\qquad
      K_X=\mathbb E[Z_X(v)Z_X(v)^{\mathsf T}\mid\mathcal C],
$$
另一块同样。则
$$
 \begin{aligned}
         A(u,v)&=Z_X(u)\cdot Z_X(v),\quad
         B(u,v)=Z_Y(u)\cdot Z_Y(v),\\
         \operatorname{tr}K_X&=\epsilon n_X=:a,\qquad
         \operatorname{tr}K_Y=\epsilon n_Y=:b .
 \end{aligned}
$$
对任意非负整数 $r,s$，只要至少一个为奇数，就有
$$
  \boxed{\qquad
    \mathbb E\left\|
        \mathbb E[Z_X^{\otimes r}\otimes Z_Y^{\otimes s}\mid\mathcal C]
                     \right\|_{\rm HS}^2\to0 .
       \qquad}                                                       \tag{1}
$$
左边等于 $\mathbb E[A(u,v)^r B(u,v)^s]$。按次数的 Poisson 表示，$(A,B,a,b)$ 在全部固定矩下与
$(P-P',Q'-Q,P+P',Q+Q')$ 有共同极限。两块各自两份磁平方在极限中是四个相互独立的卡方变量，分别有自由度 $p,p,q,q$。于是 (1) 成立，且 $a+b$ 的各固定阶矩一致有界。共同乘上任意一致有界的 $\mathcal C$ 测试也保留 (1)，因为左边是非负平方。

## 耦合第二套方向

存在给定 $\mathcal C$ 的自耦合 $(v,\widetilde v)$，在此条件下与 $u$ 独立，满足
$$
 \boxed{\begin{aligned}
  \mathbb E\big[&
     (Z_X(v)+Z_X(\widetilde v))^{\mathsf T}
                    K_X(Z_X(v)+Z_X(\widetilde v))\\
             &+(Z_Y(v)-Z_Y(\widetilde v))^{\mathsf T}
                    K_Y(Z_Y(v)-Z_Y(\widetilde v))\big]\to0 .
 \end{aligned}}                                                       \tag{2}
$$
只需在两个块内分别按 $K$ 的大特征值方向选取耦合。具体先限制 $a+b\le L$。每块保留前 $k$ 个特征向量，不足补零。两块合在一起，投影后的两个输入 $(-Z_X(v),Z_Y(v))$ 与 $(Z_X(v),Z_Y(v))$ 都在 $\mathbb R^{2k}$ 的半径 $\sqrt L$ 球中，特征向量只需依赖 $\mathcal C$。由 (1)，对每个固定多项式，这两个条件律的积分差在所限事件上的平均绝对值趋零。极化方向允许随资料选取，因为投影是收缩，张量范数在选取前已控制。紧球上一致逼近和取有限网使所有以零为基点的 Lipschitz 常数一测试的上确界有同一结论。由一阶运输对偶，固定 $k,L$ 时可使投影的平均平方距离趋零，平方只多付球的直径。若不作特征向量的可测选择，可利用每个合并表的方向空间有限，直接取使 (2) 最小的运输表，在并列时按编号取一份极点。

其余特征值至多 $L/(k+1)$，故 (2) 中的尾项至多 $4L^2/(k+1)$。在 $a+b>L$ 上，任一耦合代价至多 $4(a+b)^2$。先送图列，再送 $k$ 及 $L$，得到 (2)。等价地，该耦合使
$$
         A(u,\widetilde v)+A(u,v)\to0,\qquad
         B(u,\widetilde v)-B(u,v)\to0                              \tag{3}
$$
于二阶均方，直接在平方后对独立的 $u$ 积分即可。用 $a+b$ 的高阶矩，(3) 在任意固定有限阶均方根以上范数下也成立。

## 两批物理样本

在 $(u,v)$ 和 $(u,\widetilde v)$ 两套赋号中，分别补取物理读数的条件律。具体只先读出分块的真振幅及两块在两份图中的虚边次数。它们在各自一侧的边缘都是[次数表示](polegram.md#有限图的三份正核)的精确边缘。给定这些量，可以按物理样本先行、再抽次数的联合律补全角度。并不声称这些新补的角度重新展开后还给预先指定的每一份真键重数。

记第二批物理样本加波浪号。由 (3) 及 $a,b$ 不动，得
$$
    \boxed{\qquad
        (\widetilde P,\widetilde P',\widetilde Q,\widetilde Q')
                    -(P',P,Q,Q')\to0
                     \quad\text{于所有固定有限阶平均范数}.
        \qquad}                                                       \tag{4}
$$
确实每批内的磁平方减去 $\epsilon$ 乘本块本份次数的差都由 Poisson 误差控制。这也可以用于有限多个有同一极点极限的预测窗。在每一批内由原边的磁极点性质，所增磁窗的读数与原窗口误差趋零。

位置上的振幅无序对逐点不动。令 $S$ 为从 $v$ 到 $\widetilde v$ 改号的边副本集。二维块中 $S$ 对 $v$ 的方向逐点守恒，一维块中选中度数为偶。各点所有激活半边在 $S$ 中的选择相同。用 $E$ 表选中激活半边的点，再加无激活而独立排序号改变的点，则
$$
      \boxed{\qquad
              \sum_{i\in E} H_i\big(|X_i|^2-|X_i'|^2\big)
                           -\tfrac qN(P-P')\to0 .
           \qquad}                                                   \tag{5}
$$
左边的和正是 $D-\widetilde D$。用[去迹关系](../arrival/polemode.md#逼近磁极点)给
$D-\langle D\rangle=\tfrac qN(P-p)-\tfrac pN(Q-q)+o(1)$，代入 (4) 即得。任何固定多份 $H$ 的 (5) 用同一换份集。

## 一个可同时指定很多边的事件

固定 $0<r_-<r_+$，取 $0<\eta<1/4$。在 $a,b\in[r_-,r_+]$ 且
$A(u,v)>(1-\eta)a,\ B(u,v)>(1-\eta)b$ 的事件上，两块的虚边至少各有 $1-\eta/2$ 比例是正副本号。该事件对每个固定 $\eta$ 有严格正的极限概率，由独立卡方律即可。由 (3)，在此条件下以趋于一的概率同时有
$$
         |S\cap\{X\text{ 虚边}\}|\ge(1-2\eta)n_X,\qquad
         |S\cap\{Y\text{ 虚边}\}|\le2\eta n_Y .
$$
所以这种换份能同时选择一块的几乎全部虚边，并在另一块几乎不选。这里保持了全部原方向 $u$，却改变了部分点的振幅排序号。与[两活轴的主类](poleclass.md)相比，原双样本的旁轴并未给定为同一份，因而没有在同一份条件律中同时得到不能换份与可以换份。

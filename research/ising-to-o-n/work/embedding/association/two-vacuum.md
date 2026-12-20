# 两份真空重数并集与直线后验不成序

用[无向直线记录](director.md)的记号。有限图取零场 XY，端点为 $x,y$。可令 $s_y=e_1$，亦可按共同转角平均并读出 $s_y$。设
$$
 D=\mathbb E\big|\mathbb E[s_x\mid(s_js_j^{\mathsf T})_j,s_y]\big|^2,
 \qquad
 W=\Pr\{x\longleftrightarrow y\text{ 在两份独立真空 Taylor 重数的并中}\}.
$$
单份真空重数指把 $\exp(\sum J_{ab}s_a\cdot s_b)$ 按各边幂展开，积分自旋后按零场配分归一。每个积分非负，因为每个点积都是两种相反整数荷的等权平均。

对单边或树有 $D\le W$，但即便取三维最近邻子图、边强全部任意小，也不存在通用常数使 $D\le C W$。

## 树上比较

单边强度为 $b$，令 $c=\cos\alpha$，$I_k(b)=\int e^{bc}\cos(k\alpha)\,d\alpha/(2\pi)$。给定两个无向直线，后验符号二点的绝对值是 $|\tanh(bc)|$。直线间相对角的权正比于 $\cosh(bc)$，所以
$$
        D=1-\frac{\int \operatorname{sech}(bc)\,d\alpha/(2\pi)}{I_0(b)}
           \le 1-I_0(b)^{-2}=W .
$$
不等式由 Jensen。真空重数取零的概率是 $1/I_0(b)$，故末式成立。

更一般地，两张图只共享一枚割点，且端点分别在割点的两侧，则 $D,W$ 各自等于两段数值的乘积。对 $W$，给割点固定角后，每张图上各重数的积分都不依赖该角，所以两份真空图逐段独立。对 $D$，给定直线，后验是边强 $J_{ij}d_i\cdot d_j$ 的 Ising，$d_j$ 为任取的单位代表。其两点沿割点相乘，平方后不依赖各代表的正负。两段的相对角也独立，故二阶矩相乘。由此得到树上的比较。

## 两个并行中点

取端点 $x,y$ 和中点 $j,k$，四条边 $xj,xk,yj,yk$ 的强度均为 $\epsilon$。另在 $j,k$ 间接一条长度 $l\ge1$ 的简单路，各边强度 $b$，路的内部不经过 $x,y$。先固定 $l,b$，令 $\epsilon\downarrow0$。

令 $\alpha_1,\dots,\alpha_l$ 是该路的角增量，记
$$
       c=\cos(\alpha_1+\cdots+\alpha_l),\qquad
       H=\prod_{a=1}^l\tanh(b\cos\alpha_a),\qquad
       G=(I_1(b)/I_0(b))^l,\qquad U=(1-I_0(b)^{-2})^l .
$$
以下 $\mathbb E_0$ 使用独立 $\alpha_a$，每个按 $\cosh(b\cos\alpha_a)/I_0(b)$ 相对均匀角取样。对无向直线的函数，这和普通零场路上的相对角给出同一个分布。特别地 $\mathbb E_0(cH)=G$，普通路上的 $\mathbb E c^2=\mathbb E_0 c^2$。

## 直线记录的首项

给定所有直线，取路径上的单位代表 $d_j,d_k$，记夹角余弦为 $c$。中间路的后验 Ising 二点为 $H$。将四条弱边加回，后验的 $x,y$ 符号二点为
$$
       \epsilon^2 d_x^{\mathsf T} B d_y+O(\epsilon^4),
       \qquad
       B=d_jd_j^{\mathsf T}+d_kd_k^{\mathsf T}
                           +H(d_jd_k^{\mathsf T}+d_kd_j^{\mathsf T}).
$$
这是因为分子在 $x,y$ 各要取奇数枚弱边副本，最低阶在两点各取一枚。分母归一因子相对首项为 $1+O(\epsilon^2)$。固定有限图上的余项对所有角一致。

取平方后，只需在 $\epsilon=0$ 的直线分布中计算四阶项。可先取全部自旋的共同转角均匀，因为后验二点的平方不见这个角。此时 $d_x,d_y$ 是独立均匀直线，内积平方平均给 $\operatorname{tr}(B^2)/4$。$B$ 在 $d_j+d_k,d_j-d_k$ 两个方向上的特征值为 $(1+c)(1+H),(1-c)(1-H)$，退化时由连续性处理。因此
$$
          \lim_{\epsilon\downarrow0}D/\epsilon^4
               =\tfrac12\mathbb E_0[(1+c^2)(1+H^2)+4cH].             \tag{1}
$$

## 并集的首项

在两份真空图的并中两端均有正度数，最低阶要求每端恰有两枚弱边副本，并且这两枚在同一份真空图内。给定中点自旋，某一端的二阶项为
$$
  \tfrac12\int [s_x\cdot(s_j+s_k)]^2\,ds_x
          =\tfrac12(1+s_j\cdot s_k).
$$
两端的二阶项都落在同一份真空图中有两种选择，落在不同图中也有两种。合计得到四阶系数
$$
            \tfrac12\left[1+2G+\mathbb E_0 c^2+(1+G)^2\right].
$$
其中不连通的情形必须是两端各只接一个中点，且所接中点不同，同时中间路的两份真空图的并不连通 $j,k$。只接一个指定中点时，每份图给该端二阶系数 $1/4$，积分后与中点角无关。因此要减去 $2(2/4)^2(1-U)$。这证明
$$
          \lim_{\epsilon\downarrow0}W/\epsilon^4
                    =\tfrac12[1+4G+\mathbb E_0 c^2+G^2+U].           \tag{2}
$$
这两端正度数事件的分子没有低于四阶的项，所以归一配分只需零阶值。

## 反号及任意大比值

由 (1)–(2)，
$$
     \lim_{\epsilon\downarrow0}\frac{D-W}{\epsilon^4}
              =\tfrac12\big[\mathbb E_0(1+c^2)H^2-G^2-U\big].
$$
令 $b\downarrow0$，利用
$\int\cos^2\alpha\,d\alpha/(2\pi)=1/2$ 和
$\int\cos^2\alpha\,e^{2\mathrm i\alpha}\,d\alpha/(2\pi)=1/4$，得
$$
 \begin{aligned}
    b^{-2l}\mathbb E_0(1+c^2)H^2
                  &\longrightarrow \tfrac32\,2^{-l}+\tfrac12\,4^{-l},\\
    b^{-2l}G^2&\longrightarrow4^{-l},\qquad
    b^{-2l}U\longrightarrow2^{-l}.
 \end{aligned}
$$
故先取充分小的正 $b$，再取充分小的正 $\epsilon$，便有 $D>W$。例如 $l=1$ 时，$\epsilon^4$ 系数之差为 $b^2/16+O(b^4)$。

取 $l=4$ 可放在三维最近邻格上。用
$x=(0,0,0),y=(1,1,0),j=(1,0,0),k=(0,1,0)$，中间路从 $j$ 经过 $(1,0,1),(1,1,1),(0,1,1)$ 到 $k$。只使用列出的边。按 $(1,1,0)$ 整数倍连续平移这张图，相邻两段只共享一枚端点。取 $r$ 段后总比值为 $(D/W)^r$，无统一上界。

这一障碍针对任意弱非均匀耦合及可删边图。它没有决定临界等强立方盒上 $D$ 与边界磁化的比较。

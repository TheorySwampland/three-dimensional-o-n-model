# 给定全图平面长度后低频角流的预测

沿用[只积分平面角](angle.md)的 $\mu_M,\pi,D$，固定 $1\le d\le l/8$。取 $D_0$ 为离 $D$ 各面去掉 $d$ 层的内盒，$E_0$ 为起点在 $D_0$ 的三种正向格边。为使端点留有余量，下文先设 $d\ge8$。记
$$
      \mathcal F_D=\sigma((r_i)_{i\in D},(u_i)_{i\notin D}),\qquad
      P_{bb'}^M=
       \mu_M[\mu_M(j_b\mid\mathcal F_D)\mu_M(j_{b'}\mid\mathcal F_D)],
                        \quad b,b'\in E_0 .
$$
它只用一个盒及紧邻的局部律。令 $P$ 为将 $\mu_M$ 换成 $\pi$ 的版本，等价于用同一条件圆周核积分后取极限。以下为研究证明，待复核。

## 结论

矩阵 $P^M,P$ 都有
$$
      \boxed{\qquad
          0\preceq P\preceq C I,\qquad
                  \operatorname{Tr}P\le C l^2/d .
       \qquad}                                                       \tag{1}
$$
有限环面只要求放得下 $D$ 和一圈不相接的外部缓冲，譬如 $M\ge16l$。这是[角流预测 (2)](../arm/prediction.md#结论)在读出全部长度、只给外面角度时的结果。先固定任意半径表，此时可在圆周图上用没有对数的角度互信息界。这里不需要对给定的半径再平均来消去坏环境。

## 一　圆周信息

给定全环面的平面长度。对任意实边列 $v$，
$$
           \log\langle e^{\sum v_b j_b}\rangle
                     \le C\sum v_b^2 .
$$
此处尖括号只对无场条件圆周图。用[角配分的实移位](angle.md#二按一个平面比较全部盒子)即可。故角流协方差的算子范数有固定上界，预测的二阶矩阵也一样。又对 $U$ 中全部内边，给定 $W$ 中的角度后，熵变分式用任意实线性测试并逐项优化，给出
$$
        \sum_{b\subset U}\langle\langle j_b\mid\vartheta_W\rangle^2\rangle
                            \le C I(\vartheta_U:\vartheta_W).        \tag{2}
$$

取 $U$ 为 $D_0$ 及一层外邻，$W=D^c$。按[全对齐扭转 (2)](../../ising-ii/annulus/twist.md#有限图定理)，右端的信息量至多 $C_\beta l^2/d$。具体地，将 $d$ 层缓冲在中间切开，取内外两个诱导图，分隔集为切口两张邻面。在各自图中把从观测集到分隔集的角度线性升高 $\pi/2$，只在这层缓冲上有变化。固定两端全对齐时，正弦项的均值为零，故 Jensen 给每侧的配分对数差至多为 $C\beta l^2 d/d^2$，使用的是各边强度至多 $\beta$。该估计对所有长度表成立。$W$ 内的 $u_i$ 在给定半径后至多给出全部角度的信息。平均 (2) 证得 (1)。在 $1\le d<8$ 时，$E_0$ 全在 $D$ 内，直接删去 $D$ 与外界之间的 $O(l^2)$ 条边，整个角度律相对两块自由乘积律的密度至多 $e^{Cl^2}$，相对熵支配两块互信息，仍足以用 (2)。

## 二　平均边表

令 $\mathcal K$ 为 $\pi$ 上同一内部平面的相位曲率，即接触对角阵减角流协方差，按边起点作 Fourier。对任一实表 $|a|\le1$，$a_0$ 为在 $E_0$ 上的限制，补零延拓。由全方差分解，
$$
    \sum_{b\in E_0}a_b^2\pi(c_b)
      -\pi\operatorname{Var}\!\left(\sum_{b\in E_0}a_b j_b
                                     \ \middle|\ \mathcal F_D\right)
       =(a_0,\mathcal K a_0)+(a_0,P a_0) .                            \tag{3}
$$
将角流和换成 $J_D^+$ 时，区别只有 $O(l^2d)$ 条边。条件方差平均之差的绝对值按 $L^2$ 三角不等式及角流协方差界至多 $C l^3\sqrt{d/l}$。接触对角项的差也在此界内。因而在 (3) 右边只需付此误差即可处理[角积分式 (1)](angle.md#结论)。

若 $a$ 是平稳随机边表，记谱矩阵为 $\Sigma$，迹测度分解为
$$
            \operatorname{Tr}\Sigma\le B\,dk/(2\pi)^3+\sigma,\qquad
                  \sigma\ge0,\quad\|\sigma\|\le\eta .
$$
只要能这样上控，不要求 $\sigma$ 奇异。则
$$
       \boxed{\qquad
             l^{-3}\mathbb E(a_0,P a_0)
                   \le C\left(\frac{B}{ld}+\eta\right).
              \qquad}                                               \tag{4}
$$
事实上相对于上述上界取谱矩阵的 Radon–Nikodym 导数，所得正矩阵的迹至多为一。用此导数将协方差分成两份，第一份的算子范数不超过 $B$，第二份限制在 $E_0$ 后的迹至多 $l^3\eta$，分别用 (1) 的两种上界。

只须平移平均后的二点函数有这样的谱。若用有限环面的随机表，先随机平移，使其平稳。在 $M\to\infty$ 时取局部子列极限，(3) 的两个二次型都是有限矩阵，(4) 对每个聚点适用。因为环面每个固定盒的局部极限都是 $\pi$，固定 $l,d$ 后替换 $P^M$ 和接触、协方差矩阵的极限没有速度要求。

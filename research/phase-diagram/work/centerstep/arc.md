# 真自旋连续插值后的四次余项

**研究推导，待复核。** 沿用[对数球面输运](sphere.md)的配对及矩阵。对每点取 $-1\le r_i\le1$，左端为一，右端为负一。记
$$
     w_i=1-r_i^2,\qquad \alpha_i=\sqrt{1+w_i t_i^2},
     \qquad C=(U-I)(U+I)^{-1},\qquad B=C^2(I-C^2)^{-1}.
$$
取 $P$ 为在 $w_i>0$ 的各点保留全部切向、其余为零的投影。则
$$
\begin{split}
 q\le\ &C_0\beta\sum_{ij\in E} (r_i-r_j)^2
       + C_0\sum_{i:\, w_i>0\ \text{或相邻于该集}} \mathbb E t_i^4\\
       &+ C_0\mathbb E\operatorname{Tr}\big[P\min(B^2,B)\big]
       + \sum_i w_i S_i .                                           \tag{1}
\end{split}
$$
矩阵最小值按谱函数理解，$C_0$ 只依赖 $\beta,N$。$S_i$ 是两端势的奇异 Hessian 项，在下文定义。原始二阶代价为 $\operatorname{Tr}B$。本页只把小特征值部分提升一阶，尚未给出大特征值或奇异项的改进。取线性斜坡时第一项为 $O(S/n)$。

## 两份插值和行列式

设
$$
             F_i=\alpha_i m_i-r_i d_i,\qquad
             G_i=\alpha_i m_i+r_i d_i .
$$
由 $m_i\perp d_i$，两者均在单位球面。若原夹角为 $s$，$F_i$ 将从 $x_i$ 到 $y_i$ 的短弧按以下两段分开
$$
     a(s)=s/2-\arcsin(r_i\sin(s/2)),\qquad b(s)=s-a(s).
$$
两函数均非降。$F$ 在满测接触集上是单射。确实，两份配对若给相同的 $F$，本点交叉后两角各至多为 $a(s)+b(s')$ 和 $a(s')+b(s)$。两上界均在 $s,s'$ 间，和不变。对数成本关于角度为递增凸函数，所以交叉总成本不增。按[接触点的一阶唯一性](sphere.md#最优势和接触点)，两份配对相同。$G$ 同理。

在每个短弧上用平行标架。视 $x_i,y_i$ 为独立变量，径向微分是沿短弧移动两端点，$F_i$ 对它们的系数分别为
$(1+r_i/\alpha_i)/2,(1-r_i/\alpha_i)/2$。横向移动两端点时夹角一阶不变，由 $F_i$ 的定义，系数为 $(\alpha_i+r_i)/2,(\alpha_i-r_i)/2$。$G_i$ 交换两系数。角为零时按连续极限。令 $R$ 每块为 $(r_i/\alpha_i) I$，$A_\pm=(I\pm R)/2$。因此除每点横向的 $\alpha_i$ 因子外，复合最优输运后的两份微分为 $A_++A_- D T$ 和 $A_-+A_+ D T$。由 $D T=D^{-1/2} U D^{1/2}$，且 $A_\pm$ 和 $D$ 交换，得
$$
 \log\frac{\operatorname{Jac} F\operatorname{Jac}G}{\operatorname{Jac} T}
    =(N-2)\sum_i\log(1+w_i t_i^2)+
       \log\frac{\det(I-(RC)^2)}{\det(I-C^2)} .                    \tag{2}
$$
两份行列式均正，因为 $\|C\|_{\rm op}<1$ 且 $\|R\|_{\rm op}\le1$。上式只在每个微分点应用常矩阵公式，$r_i$ 事先固定，$\alpha_i$ 的依赖已在径向系数中计入。

## 权和真实能量

$U,V$ 在几乎处处互为逆，因为[两方向的通常微分](sphere.md#切换任意一部分坐标)互逆。以
$$
 S_i=-\frac12\left(
        \int p_0\,d(\Delta_i\phi)^s
             +\int p_1\,d(\Delta_i\psi)^s\right)\ge0
$$
表示两个奇异分部项，其中 $p_a$ 是 $aa$ 图的概率密度，$\Delta_i$ 此处为散度作用在梯度上的球面 Laplace 算子。于是内部逐点有
$$
  \beta\sum_{j\sim i}\mathbb E[d_i\cdot d_j-t_i^2m_i\cdot m_j]
    =(N-2)\mathbb E t_i^2+J_i+S_i,\qquad
  J_i=\mathbb E(1+t_i^2)\operatorname{Tr}B_{ii}.                    \tag{3}
$$
这是[球面分部 (5)](sphere.md#加权分部)取常权一后保留奇异部分的等式。再用同一分部取 $w(t)=t^2$，舍掉非负的径向导数项，得
$$
     \mathbb E[t_i^2(1+t_i^2)\operatorname{Tr}B_{ii}]
              \le C_1\sum_{j\sim i}\mathbb E(t_i^4+t_j^4).          \tag{4}
$$
因右侧只需控制 $t_i^2|d_i||d_j|+t_i^4$。权在零处的梯度场也是光滑的。

两图的原能量指数之和减去新两份能量指数，恰为
$$
 \beta\sum_i w_i\sum_{j\sim i}(d_i\cdot d_j-t_i^2m_i\cdot m_j)
  +\beta\sum_{ij\in E}\left[
       (r_i-r_j)^2 d_i\cdot d_j+(\alpha_i-\alpha_j)^2m_i\cdot m_j
                      \right].                                    \tag{5}
$$
逐边用 $2(1-r_i r_j)=w_i+w_j+(r_i-r_j)^2$ 以及 $\alpha_i^2=1+w_i t_i^2$ 得到。后一和第二项按 $|\alpha_i-1|\le w_i t_i^2/2$ 用四次项支付。

## 消去二阶贡献

按[切口的变量替换](sphere.md#切换任意一部分坐标)，交比至多是 (5) 减去 (2) 的期望。(3) 中第一项扣除对数后的代价至多为 $C\sum w_i^2\mathbb E t_i^4$。对余下的行列式，设 $A=I-R^2$，其第 $i$ 块为 $a_i I$，其中
$$
                 a_i=\frac{w_i(1+t_i^2)}{1+w_i t_i^2}.
$$
有
$$
 \log\frac{\det(I-(RC)^2)}{\det(I-C^2)}
       \ge \log\frac{\det(I-C R^2 C)}{\det(I-C^2)}
       =\operatorname{Tr}\log(I+A^{1/2}BA^{1/2}).                  \tag{6}
$$
第一步按对数展开逐项用 Schatten Hölder
$\operatorname{Tr}(RC)^{2k}\le\operatorname{Tr}(CR^2 C)^k$。第二步在行列式内移项，再用 $\det(I+XY)=\det(I+YX)$。

记 $M=A^{1/2}BA^{1/2}$。由 (3) 可见
$$
 \sum_i w_iJ_i-\mathbb E\operatorname{Tr}M
       =\sum_i\mathbb E [w_i(1+t_i^2)-a_i]\operatorname{Tr}B_{ii}.
$$
系数介于零与 $w_i^2 t_i^2(1+t_i^2)$ 之间，故由 (4) 支付。最后，$f(s)=s-\log(1+s)$ 非负凸，$f(0)=0$。以 $M$ 的单位特征向量 $u$ 测 $B$，向量 $A^{1/2}u$ 的范数至多一，故
$$
          \operatorname{Tr}f(M)
             \le\operatorname{Tr}A f(B)
             \le\operatorname{Tr}P\min(B^2,B).
$$
综合得到 (1)。一个略强的形式是保留最后一步的 $\operatorname{Tr}A f(B)$。若要用于自由盒定心，仍须同时处理四次位移、导数余项及可能的奇异质量。

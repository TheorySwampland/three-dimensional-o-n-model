# 真自旋的对数输运、统一转角和邻边能量

**研究推导，待复核。** 取[同一公共柱](posterior.md)上的 $00,11$ 图。这里直接配对真实自旋，$N\ge3$。假定两端权来自普通最近邻柱的延长，零延长也允许。每个单点对数密度的切向梯度都至多 $6\beta$，因为外接段可以先不积分，给定公共柱再对接入边的场取条件均值。内部梯度恰为 $\beta\sum_{j\sim i}P_{X_i}X_j$，其中 $P_u=I-uu^{\mathsf T}$。以下用所有实际层的自旋，不作高斯化。

## 结论

在两图间取以下加性成本的最优计划，记两份构形为 $x,y$，
$$
     \mathfrak c(x,y)=\sum_i -\log\frac{1+x_i\cdot y_i}{2},\qquad
     d_i=\frac{y_i-x_i}{2},\quad m_i=\frac{x_i+y_i}{2},\quad
     t_i=\frac{|d_i|}{|m_i|}.
$$
有逐点确定界
$$
              \boxed{\qquad t_i\le \frac{6\beta}{N-2} .\qquad}     \tag{1}
$$
即最优配对的每个角均一致远离 $\pi$，不读柱大小。还有非负量 $J_i$ 使内部每点满足
$$
          (N-2)\mathbb E t_i^2+J_i
             \le\beta\sum_{j\sim i}
                    \mathbb E[d_i\cdot d_j-t_i^2 m_i\cdot m_j].   \tag{2}
$$
$J_i$ 在下面按最优势的二阶导数定义。取任意实数 $\chi_i$，在两端层为零。置 $a_{ij}=(x_i\cdot x_j+y_i\cdot y_j)/2$，则
$$
\begin{split}
 \sum_i \chi_i^2J_i
 &+\frac\beta4\sum_{ij\in E}(\chi_i^2+\chi_j^2)
                         \mathbb E|d_i-d_j|^2\\
 &\le \sum_i\chi_i^2\mathbb E\left[
       t_i^2\left(\beta\sum_{j\sim i}(1-a_{ij})-(N-2)\right)\right]
    +C\beta\sum_{ij\in E}(\chi_i-\chi_j)^2
                                             \mathbb E(t_i^2+t_j^2).
                                                                    \tag{3}
\end{split}
$$
此外沿任意切开左右端的分割 $I,I^c$，有
$$
  \boxed{\quad
       q\le4\beta\sum_{ij:\,i\in I,j\in I^c}\mathbb E d_i\cdot d_j .
       \quad}                                                       \tag{4}
$$
因而[中心异常](posterior.md#保留对数交比所需的投影距离)要求 $\mathbb E\sum_i |d_i|^2\ge c L^2\log L$。这份下界只涉及实际自旋，且 (2)、(3) 的能量同样是实际最近邻能量。

## 最优势和接触点

为避免在对径点使用微分，先作固定有限柱上的截断。选一个小角 $\eta>0$，使任意给定的 $x,y$ 与另一份随机配对 $x',y'$ 作交叉时，有正概率所有 $x_i,y'_i$ 及 $x'_i,y_i$ 的夹角都小于 $\pi-\eta$。这只用两个边缘对乘积 Haar 的密度有上界并按有限点并集。令 $B$ 是所有这些角下整份成本的上界。在接近对径点的各单点成本大于 $2B+1$ 后作光滑有界截断，截断后仍大于 $2B$ 且不超过原值。在截断成本的最优计划支撑中，每份成本都不超过 $2B$。否则取一份上述 $x',y'$ 交叉，与两点循环单调性矛盾。故该计划也实现原成本的极小，接触处使用原公式。

取截断后的 Kantorovich 对偶势 $\phi,\psi$，满足 $\phi(x)+\psi(y)\le\mathfrak c(x,y)$，在配对上等号，并各自取成本变换。它们半凹，因为截断后的成本光滑且空间紧。按几乎处处一、二阶微分和两份正密度边缘，只须处理两端都有二阶展开的接触点。设 $r_i$ 是夹角，$e_i$ 是在 $x_i$ 处朝 $y_i$ 的单位切向，$\widehat e_i$ 是沿短弧平行移动到 $y_i$ 后的切向。则
$$
        \nabla_i\phi=-t_i e_i,\qquad
        \nabla_i\psi=t_i\widehat e_i,\qquad t_i=\tan(r_i/2).
$$
角为零时乘积取零。第一个梯度已经确定 $y_i$，反向同理。故可在满测接触集上按任一端唯一确定另一端。

把两端切空间用上述平行移动作识别。成本的两组纯 Hessian 相同，每点为 $M_i$，混合 Hessian 为 $-D_i$，其中
$$
         M_i=\frac{1-t_i^2}{2}I+t_i^2 e_i e_i^{\mathsf T},\qquad
         D_i=\frac{1+t_i^2}{2}I .
$$
纯项可由 $(-\log\cos^2(r/2))'=t$、$t'=(1+t^2)/2$ 及横向 $t\cot r$ 得到。混合项在短弧方向为 $-t'$，在垂直短弧方向为 $-1/(1+x_i\cdot y_i)$，两者相同。这一相同性是选用该成本的用处。

记对应的块矩阵为 $M,D$，设
$$
  U=D^{-1/2}(M-\nabla^2\phi)D^{-1/2},\qquad
  V=D^{-1/2}(M-\nabla^2\psi)D^{-1/2}.
$$
接触不等式的二阶型给
$$
        \begin{pmatrix} U&-I\\ -I& V\end{pmatrix}\succeq0 .
$$
特别 $U,V\succ0$，$V\succeq U^{-1}$，$U+V-2I\succeq0$。置
$$
                 J_i=\tfrac12\mathbb E\operatorname{Tr}
                                  [D_i(U+V-2I)_{ii}].
$$
因 $D_i$ 是标量乘单位阵，$J_i\ge0$。

## 加权分部

固定 $i$，令 $w\ge0$ 为光滑非降函数，取在零附近常值即可。对向量场
$w(|\nabla_i\phi|)\nabla_i\phi$ 在第一图分部，对 $\psi$ 在第二图同样分部。散度中的 Hessian 与矩阵
$$
                   W_i=w(t_i)I+t_i w'(t_i)e_i e_i^{\mathsf T}
$$
缩并。对半凹势，只取通常二阶导数给散度积分的上界。可在局部坐标把势光滑化，二阶导数有统一上界，$W_i$ 半正定且有界，散度因此有统一上界。通常二阶导数在几乎处处卷积收敛，按反向 Fatou 即得。用单位分解移到流形，截断的导数项在相加时消去。

以 $b_i^0,b_i^1$ 记两图在本点的切向对数密度梯度。两份分部相加，因 $M_i-D_i$ 在短弧方向为零，在横向为 $-t_i^2 I$，得到
$$
 \begin{split}
 (N-2)\mathbb E w(t_i)t_i^2
   &+\tfrac12\mathbb E\operatorname{Tr}
                W_i D_i (U+V-2I)_{ii}\\
   &\le \tfrac12\mathbb E w(t_i)t_i
                    [\widehat e_i\cdot b_i^1-e_i\cdot b_i^0].       \tag{5}
 \end{split}
$$
第二项非负，因为 $W_iD_i$ 半正定。右侧至多 $6\beta\mathbb E w(t_i)t_i$。取只在 $6\beta/(N-2)$ 以上严格为正的 $w$ 即得 (1)。在内部取 $w=1$，用
$$
         t_i e_i=d_i+t_i^2 m_i,\qquad
         t_i\widehat e_i=d_i-t_i^2 m_i
$$
即得 (2)。更一般地，(5) 给出同一邻边比较在 $t_i$ 高值部分的版本。

要证 (3)，注意
$$
   d_i\cdot d_j-t_i^2 m_i\cdot m_j
         =t_i^2(1-a_{ij})-F(d_i)\cdot(d_i-d_j),
        \qquad F(u)=\frac{u}{1-|u|^2}.
$$
对于 $u,v$ 记 $a=(1-|u|^2)^{-1},b=(1-|v|^2)^{-1}$。有
$$
 (u-v)\cdot(F(u)-F(v))\ge\tfrac12(a+b)|u-v|^2
$$
因为余项是 $(a-b)(|u|^2-|v|^2)/2\ge0$。把
$\chi_i^2F(u)-\chi_j^2F(v)$ 按 $\chi_i^2,\chi_j^2$ 的平均及差展开，差项用 Young 不等式及
$|F(u)+F(v)|^2\le(a+b)(a|u|^2+b|v|^2)$。遂得
$$
 (u-v)\cdot(\chi_i^2 F(u)-\chi_j^2F(v))
 \ \ge\ \tfrac14(\chi_i^2+\chi_j^2)|u-v|^2
             -C(\chi_i-\chi_j)^2(a|u|^2+b|v|^2).
$$
按边合并即得 (3)。

## 切换任意一部分坐标

在上述满测集上，记 $T(x)=y$。在两端势有二阶展开处，按一阶接触式微分，得平行标架中的
$$
           D T=D^{-1}(M-\nabla^2\phi)
                                  =D^{-1/2} U D^{1/2}.
$$
此处只需近似微分。半凹势的梯度在二阶展开点沿可微集有相应微分，可由二阶余项和半凹性取短差商得到。于是 $T$ 在满测集上可按可数份 Lipschitz 限制处理，例如按局部差商界和邻域半径分组。其任一块主子式行列式为相应 $U$ 的主子式行列式。

从 $x$ 作映射 $F=(x_I,y_{I^c})$ 和 $G=(y_I,x_{I^c})$。两者在上述满测集上分别单射。若两份输入有同一 $F$，把两份配对的 $y$ 互换后，加性成本总和完全不变。故交叉配对也在对偶势接触集内，由第一份势的一阶条件迫两份 $y$ 相同，再由逆向唯一性得输入相同。$G$ 同理。各映射使用球面体积元，故
$$
          \frac{\operatorname{Jac}F\operatorname{Jac}G}
               {\operatorname{Jac}T}
           =\frac{\det U_{II}\det U_{I^c I^c}}{\det U}\ge1.
$$
最后是正定矩阵主子式不等式。对三份映射分别用面积公式，像不满只使交叉两图的积分下界变小。和[高斯两图的变量替换](complex.md#变量替换的正则性)相同，取两下界密度的几何平均，再用 Cauchy、Jensen。端权完全配准，原作用减交叉作用只余切割的各边，恰为 $4\beta\sum d_i\cdot d_j$。得到 (4)。沿每条层间切口各取一次后求和，就得到开头所述的中心异常必要下界。

(3) 中的加权真实能量仍可能较大。只用每条边能量差至多二，无法在所需温区吸收空间梯度和 $J_i$。

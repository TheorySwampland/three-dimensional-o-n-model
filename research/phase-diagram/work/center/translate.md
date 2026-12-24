# 五分量的实对角平移和稳定多项式的协方差

**研究推导，待复核。** [五分量实高斯表示](real.md#五个分量)中的对角项来自一个在极限中消失的第六分量。仍用它作平移参数，可以得到整张多元稳定多项式及余子式的协方差核。这里不把平均后的函数当作稳定函数。

## 平移核

在二部图上固定五轴外投影，剩余自旋单位化为 $s_i=(x_i,y_i,\ldots)\in S^4$。写 $\mathcal E_0$ 为含普通边、无场的**未归一化**条件积分。用前文 $m$ 槽的实对称阵 $B$，对任意复表 $z$ 令 $Z$ 为重复到槽的对角阵，置
$$
       f_m(z)=\left(\prod_i b_i\right)\det(B+Z),\qquad
       g_{ab,m}(z)=\left(\prod_i b_i\right)
                                  [\operatorname{adj}(B+Z)]_{ab}.
$$
$B$ 和 $b_i$ 均为基础抽样，不作行列式重权。每份 $f_m$ 为实稳定多项式，因为 $\Im z_i>0$ 时矩阵虚部严格正。则对任意复表 $z,w$ 有
$$
 \boxed{\begin{aligned}
   \lim_m\mathbb E_0[f_m(z)f_m(w)]
       &=\mathcal E_0 e^{\mathrm i(z-w)\cdot x},\\
   \lim_m\mathbb E_0\sum_{a:i(a)=i,\ b:i(b)=j}g_{ab,m}(z)g_{ab,m}(w)
       &=2\mathcal E_0\big[y_i y_j e^{\mathrm i(z-w)\cdot x}\big].
 \end{aligned}}                                                       \tag{1}
$$
这两式在紧集上一致，也可作任意固定阶导数。特别是右边只读差 $z-w$，即使两份实平移量很大，只要相同就没有影响。第二个等号中 $y_i y_j$ 的积分在先给定全部 $x$ 后非负，因为余下方向的对应分量可由零场铁磁符号平均。故这张核只需一份非负谱测度，频率逐点落在 $[-1,1]$。

### 证明

先取 $z=v-\mathrm i u,\ w=v+\mathrm i u$，$v$ 实且 $u>0$。有
$$
         f_m(z) f_m(w)=
          \left(\prod_i b_i^2\right)
            |\det(U+\mathrm i(B+V))|^2 .
$$
在[消去第六个分量](real.md#只消去第六个分量)的证明中，改变 $B$ 的对角元只相当于改变第六轴的生成参数，把每点的根表 $t_a$ 同时加上 $\sigma_i v_i$。生成函数的极限完全不读该参数。所以第一式仍等于 $\mathcal E_0 e^{2u\cdot x}$。同页的逐记录场导数证明对 $B+V$ 照用，第二式由[横向读数 (2)](real.md#六个分量)乘回行列式模方得到。这里 $\operatorname{adj}$ 出现在未归一化表达式中，不要求在奇异处取逆。

更明确地，任意复 $v,u$ 下左边两份有限阶多项式分别是消去第六轴前的单点泛函积分、第 $i,j$ 点加 $2y_i y_j$ 的相同积分。这对上述实 $v,u$ 已由 Pfaffian 和逆矩阵证明，因此是多项式恒等式。单点单项式的泛函模至多为一，故图的指数展开在复参数紧集上一致绝对受控，也包括其固定阶导数。极限不读 $v$，再改回 $z,w$ 即得 (1)。

## 实平移上的梯度

在全部 $v$ 实时，上述多项式满足逐样本恒等式
$$
  (\partial_i f_m)(\partial_j f_m)-f_m\partial_{ij} f_m
           =\sum_{a:i(a)=i,\ b:i(b)=j} g_{ab,m}^2\ge0 .
$$
这是 Jacobi 公式与实对称性，在奇异处由连续性仍成立。由 (1) 可得更一般的梯度范数。令 $H$ 为实系数多项式，$H(\partial)$ 的变量依次换成各实平移的偏导，记 $\|\,\cdot\,\|_2$ 为基础积分下范数。则
$$
 \begin{aligned}
    \lim_m\|H(\partial)f_m(v)\|_2^2
            &=\mathcal E_0 |H(\mathrm i x)|^2,\\
    \lim_m\sum_{a:i(a)=i,\ b:i(b)=j}
                \|H(\partial)g_{ab,m}(v)\|_2^2
            &=2\mathcal E_0 [y_i y_j |H(\mathrm i x)|^2].
 \end{aligned}
$$
例如单坐标任意阶导数的后一范数平方和都至多为 $2\mathcal E_0(y_i y_j)$，用了先给定 $x$ 的正性。该结论对固定图和任意固定次数成立，不必按底点表的最大槽数付费。同样的公式在 $v-\mathrm i u$ 处取模方时只需在右边加上 $e^{2u\cdot x}$。

## 正场下的复数读数

在 $z=v-\mathrm i u$，$u>0$，按 $|f_m(z)|^2$ 对基础律重权并归一，期望记 $\mathbb E_m$。写
$$
 G=(U+\mathrm i(B+V))^{-1}=P-\mathrm i Q,\qquad
 p_i=\operatorname{tr}P_{ii},\quad q_i=\operatorname{tr}Q_{ii} ,
$$
此处 $ii$ 为底点块，$P,Q$ 都是实对称。以 $\langle\,\cdot\,\rangle$ 表示物理图上按 $e^{2u\cdot x}$ 重权并归一的均值。则
$$
 \boxed{\begin{aligned}
       \lim_m\mathbb E_m(p_i-\mathrm i q_i)&=\langle x_i\rangle ,\\
       \lim_m\mathbb E_m(p_i-\mathrm i q_i)(p_j+\mathrm i q_j)
                       &=\langle x_i x_j\rangle ,\\
       \lim_m\mathbb E_m\big(2q_i q_j+\|P_{ij}\|_{\rm HS}^2
                         -\|Q_{ij}\|_{\rm HS}^2\big)&=0 .
 \end{aligned}}                                                       \tag{2}
$$
首两行分别在 (1) 第一式的第一份多项式求一次导数、两份各求一次导数，用 $\partial_i\log f_m(z)=\mathrm i p_i+q_i$。最后一行来自 $v_i,v_j$ 的混合对数配分导数在极限为零。逐记录的两次导数分别是 $2q_i$ 和 $2\Re\operatorname{tr}G_{ij}G_{ji}$。各项有界可取共同子列，但这几式并不保证它们分别有全列极限。具体地，[实高斯读数](real.md#六个分量)第三行涉及 $\mathbb E_m p_i p_j-\mathbb E_m\|P_{ij}\|_{\rm HS}^2$，本页首两行给 $\mathbb E_m p_i p_j+\mathbb E_m q_i q_j$。后者在 $i=j$ 时给 $p_i,q_i$ 二阶矩的有界性，(1) 第二式给 $P_{ij},Q_{ij}$ 两个块的二阶矩有界性。

(2) 只给纵向协方差是复读数的协方差极限，未推出它的各个矩阵元非负。

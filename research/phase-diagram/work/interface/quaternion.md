# 三分量的四元数行列式

**研究推导，待复核。** [四分量表示](../center/determinant.md)在三分量也有对应物。这里每个槽放两维复空间，用独立的四元数高斯块。场角响应逐样本没有一阶项。底图可以有奇圈。若进一步取二部图，还能作[两个平面曲率的比较](../center/curvature.md)。

## 结论

取有限无自环铁磁图，$N\ge3$，第一轴 $X$ 有严格正场 $h_i$。给定前三轴以外的投影，令 $r_i>0$ 为剩余半径，$s_i=(X_i,Y_i,Z_i)/r_i$ 为单位三维向量。其条件配分 $\mathcal Z$ 使用均匀概率先验，指数只保留前三轴的作用。记
$$
          c_{ij}=\beta_{ij}r_i r_j/2,\qquad u_i=h_i r_i/2 .
$$
每点取 $d_i\ge0$ 个有编号的槽，记 $i(a)$ 为槽 $a$ 的底点，总数 $n=\sum_i d_i$。用槽对角块 $U_{aa}=u_{i(a)} I_2$，下文写 $u_a=u_{i(a)}$。矩阵 $B$ 是 $2n$ 阶反 Hermite 阵，$2\times2$ 块按下述方式取值。

* 每对底点相邻的槽任选一个方向，独立抽取
  $$
       B_{ab}=\begin{pmatrix}\alpha&\delta\\-\bar\delta&\bar\alpha\end{pmatrix},
          \qquad
       \mathbb E_0|\alpha|^2=\mathbb E_0|\delta|^2=c_{i(a)i(b)}/2 ,
  $$
    其中 $\alpha,\delta$ 是独立中心圆对称复高斯。
* 置 $B_{ba}=-B_{ab}^*$。其他块为零。

令 $D=\det(U+B)$，$G=(U+B)^{-1}$，$P=(G+G^*)/2$，有 $D>0$。以 $(x)_k=x(x+1)\cdots(x+k-1)$ 为上升阶乘，空积为一。则
$$
   \boxed{\quad
      \mathcal Z=\sum_{d\ge0}
           \frac{\mathbb E_0 D}{\prod_i d_i! (3/2)_{d_i}} .
   \quad}                                                            \tag{1}
$$
按 (1) 的右侧归一，记联合期望为 $\mathbb E$。对任意点 $i,j$，包括重合，有
$$
    \boxed{\quad
    \begin{aligned}
       \langle X_i\rangle&=\frac{r_i}{2}\mathbb E
                               \sum_{a:i(a)=i}\operatorname{tr} P_{aa},\\
       \langle Y_iY_j\rangle&=\frac{r_i r_j}{4}\mathbb E
                 \sum_{a:i(a)=i,\ b:i(b)=j}\|G_{ab}\|_{\rm HS}^2 .
    \end{aligned}
    \quad}                                                           \tag{2}
$$
于是任意实列 $\lambda$ 的场角响应为
$$
    \Gamma=\tfrac12\sum_{i,j} h_i h_j\langle Y_iY_j\rangle
                                        (\lambda_i-\lambda_j)^2
          =\tfrac12\mathbb E\sum_{a,b}u_a u_b\|G_{ab}\|_{\rm HS}^2
                                        (\lambda_a-\lambda_b)^2 .    \tag{3}
$$
这里 $\lambda_a=\lambda_{i(a)}$。最后可按所给投影的原边缘平均。条件图上没有用 $N$ 的上界。

## 三个二形式

在有序正交基 $1,\mathbf i,\mathbf j,\mathbf k$ 上，将四元数看成 $\mathbb R^4$。用 $L_1,L_2,L_3$ 表示分别左乘三个虚单位的实矩阵。它们反对称，平方为 $-I$，不同者反交换，$L_1 L_2=L_3$。按右乘矩阵 $R_q$ 与 $L_p$ 交换。

每槽放四个反交换变量 $\eta_{a1},\ldots,\eta_{a4}$，其平方都为零。只用有限维外代数。取
$$
         \Phi_a^p=\tfrac12\eta_a^{\mathsf T}L_p\eta_a,\qquad
         \omega_a=\eta_{a1}\eta_{a2}\eta_{a3}\eta_{a4}.
$$
这些偶次元相互交换。直接按上述基相乘，或用 $\operatorname{Pf}(\sum t_p L_p)=\sum t_p^2$，得到
$$
                  \Phi_a^p\Phi_a^q=2\mathbf1_{p=q}\omega_a .
$$
这里 Pfaffian 取 $\operatorname{Pf} L_1=1$ 的符号。因为 $L_1$ 在两张坐标平面上都是同向的直角旋转，平方根的这个符号也由行列式和连续性确定。

令 $S_i^p=\tfrac12\sum_{a:i(a)=i}\Phi_a^p$。从 $\prod_{l=1}^{2d_i} S_i^{p_l}$ 中取 $\prod_{a:i(a)=i}\omega_a$ 的系数，要把每两根腿放到同一槽，再给每对指定一个槽。结果是
$$
                \frac{d_i!}{2^{d_i}}
                    \sum_{\pi\text{ 配对}}\prod_{lm\in\pi}
                                              \mathbf1_{p_l=p_m}.
$$
别的腿数不贡献。除以 $d_i!(3/2)_{d_i}$，按 $d_i$ 求和，正是单位三维球面的矩。后者例如可由标准高斯的方向与模长独立、模长 $2d_i$ 次矩为 $2^{d_i}(3/2)_{d_i}$ 得到。故把原指数中的 $s_i$ 换成 $S_i$，对每槽取最高次，再按 (1) 的分母求和，就恢复原配分。

## 每条普通边上的高斯积分

对一对普通槽，取四元数 $q$ 的四个实坐标独立高斯，方差 $c_{ij}/4$。有
$$
 \mathbb E_0 \exp(\mathrm i\eta_a^{\mathsf T}R_q\eta_b)
              =\exp\left(\frac{c_{ij}}{2}
                          \sum_{p=1}^3\Phi_a^p\Phi_b^p\right).      \tag{4}
$$
说明常数。写 $q=|q|v$，$v$ 是均匀单位四元数，$\mathbb E_0|q|^2=c_{ij}$。右乘单位四元数在二形式上作正交变换，平均为不变子空间的正交投影。不变的反对称阵正是 $L_1,L_2,L_3$ 的张成。事实上它必须与所有右乘交换，故在任意四元数上的作用已由 $1$ 的像决定，是一个左乘，而反对称性使左乘元实部为零。各 $L_p$ 的上三角元作为二形式，相互正交且范数平方为二。因此
$$
    \mathbb E_0\det(R_q)_{\{k,l\},\{m,n\}}
            =\frac{c_{ij}}2\sum_{p=1}^3(L_p)_{kl}(L_p)_{mn},
                  \qquad k<l,\quad m<n.
$$
用高斯指数公式，$-\tfrac12\mathbb E_0(\eta_a^{\mathsf T}R_q\eta_b)^2$ 在 $\eta_{ak}\eta_{al}\eta_{bm}\eta_{bn}$ 上的系数正是该二阶子式均值。交换两个反交换变量给出的负号抵消了 $\mathrm i^2$，从而有 (4)。这里高斯指数公式是有限个系数的恒等式。

将各有向代表上的 $R_q$ 拼成实反对称矩阵 $A$，反向块为负转置。对每个 $p$，全槽左乘 $L_p$ 与 $A$ 交换。逐对用 (4)，因 $c_{ij}/2=\beta_{ij}r_i r_j/4$，恰好给出上一节中替换后的所有普通边项。于是固定 $d$ 下的最高次系数为
$$
           \mathbb E_0\operatorname{Pf}\mathcal A,
        \qquad
           \mathcal A= U L_1 +\mathrm i A .                          \tag{5}
$$
此处 $U$ 在实四维槽上按相同标量作用。Pfaffian 就是 $\exp(\eta^{\mathsf T}\mathcal A\eta/2)$ 的最高次系数。

## Pfaffian 的正号

将空间复化，先取 $L_1$ 的 $+\mathrm i$ 特征空间的逐槽正交基，再用 $L_2$ 把它送到 $-\mathrm i$ 特征空间。在这个基下
$$
    L_1=\begin{pmatrix}\mathrm i I&0\\0&-\mathrm i I\end{pmatrix},
    \quad L_2=\begin{pmatrix}0&-I\\I&0\end{pmatrix},
    \quad A=\begin{pmatrix}B&0\\0&B\end{pmatrix}.
$$
在 $+\mathrm i$ 空间，右乘 $q$ 的矩阵就是开头的四元数块。具体地，以左乘 $\mathbf i$ 给实空间复结构，把四元数写成 $z+w\mathbf j$，$z,w\in\mathbb C$。右乘 $a+b\mathbf j$ 把它变成 $(za-w\bar b)+(zb+w\bar a)\mathbf j$，取 $\alpha=a,\delta=-\bar b$ 即得。

$B^*=-B$，且每块与同一个平方为 $-I$ 的反酉变换 $v\mapsto \left(\begin{smallmatrix}0&1\\-1&0\end{smallmatrix}\right)\bar v$ 交换。因此 $U^{-1/2}B U^{-1/2}$ 的非零本征值成对为 $\pm\mathrm i t$，得 $\det(U+B)=\det(U-B)>0$。上面的基变换只用来计算行列式，给出 $\det\mathcal A=\det(U+B)^2$。在 $A=0$ 时原有序实基的 Pfaffian 为 $\prod_a u_a^2$，沿线性放大 $A$ 的过程中不为零，故
$$
                        \operatorname{Pf}\mathcal A=D .
$$
这证明了 (1)。各槽数求和可逐次取固定阶导数，因为球面偶矩配对后是非负展开，对参数在紧集内的任意固定阶插入可用略大系数的绝对指数展开控制。

## 场角导数

磁化式来自对 $h_i$ 求导。再在场中用 $\cosh(t\lambda_a)L_1+\mathrm i\sinh(t\lambda_a)L_2$ 代替 $L_1$，这等于原角积分中将 $h_i X_i$ 换成 $h_i(X_i\cosh(t\lambda_i)+\mathrm iY_i\sinh(t\lambda_i))$。令 $\Lambda$ 为槽对角位势。原点处
$$
 \mathcal A^{-1}\mathcal A'
       =\begin{pmatrix}0&-G U\Lambda\\-G^* U\Lambda&0\end{pmatrix},
 \qquad
 \mathcal A^{-1}\mathcal A''
       =\begin{pmatrix}G U\Lambda^2&0\\0&G^* U\Lambda^2\end{pmatrix}.
$$
故每份记录的对数 Pfaffian 一阶为零，二阶为
$$
       \operatorname{tr}P U\Lambda^2-
                    \operatorname{tr}G U\Lambda G^* U\Lambda .
$$
用 $P=G U G^*=G^* U G$，即为 (3) 右边被平均的量。原角积分用整体旋转得同一响应的左边。将 $B$ 换成 $-B$ 不改概率且把 $G$ 换成 $G^*$，故平均的块模方关于两端对称。比较二次型的非对角元，再用 $\sum_j h_j\langle Y_i Y_j\rangle=\langle X_i\rangle$ 和逐样本的 $P=G U G^*$ 确定对角元，就得到 (2)。正场下所有逆矩阵运算都可先固定槽数进行。若只在部分点有场，可从严格正场取极限，不能略去零场时行列式为零的插入样本。

## 二部图上的平面曲率

仍以三轴条件图为准。对实反对称边表 $q_{ij}$，在指定平面上给普通边作扭转 $t q_{ij}$，记负对数配分在零处的二阶导数为 $K_{XY}(q)$ 或 $K_{YZ}(q)$。若底图二部，令 $W_{ab}=q_{i(a)i(b)}B_{ab}$，它是 Hermite 阵，则
$$
       \boxed{\qquad
       K_{XY}(q)-K_{YZ}(q)
               =\tfrac12\mathbb E\operatorname{tr}P W P W\ge0 .
       \qquad}                                                       \tag{6}
$$
给普通边的块换成 $\exp(t q_{ij} L_k/2)R_q$，这里 $R_q$ 的下标仍指 (4) 的高斯四元数。对反向取负转置。按 (4) 的证明，这在三个二形式上给出绕第 $k$ 轴转角 $t q_{ij}$ 的旋转，因为在虚四元数上是由 $\exp(t q_{ij}\mathbf e_k/2)$ 的共轭作用。选取旋转正向的约定不影响二阶导数。

在 (5) 的矩阵上微分，$\mathcal A''$ 与所用轴无关。对 $k=1,2$，$\mathcal A^{-1}\mathcal A'$ 依次为
$$
       \tfrac{\mathrm i}2
         \begin{pmatrix}GW&0\\0&G^*W\end{pmatrix},
       \qquad
       \tfrac12
         \begin{pmatrix}0&-GW\\-G^*W&0\end{pmatrix}.
$$
若 $S$ 为二部符号，则 $G^*=SGS$，$P$ 在两侧间的块为零，$W$ 只在两侧间有块。因而两矩阵都逐记录无迹。$k=2$ 给 $XZ$ 平面，按固定第一轴的旋转对称性与 $XY$ 相同。对两个对数 Pfaffian 的负二阶导数作差，就有
$$
       \tfrac14\mathbb E\left[
           \operatorname{tr}G W G^* W+
              \Re\operatorname{tr}G W G W\right]
           =\tfrac12\mathbb E\operatorname{tr}P W P W .
$$
右边是 $P^{1/2} W P^{1/2}$ 的 Hilbert–Schmidt 范数平方均值的一半。若无二部性，$k=1$ 的一阶项还给曲率差增加 $-\mathbb E(\operatorname{tr}P W)^2/4$。

相邻槽异侧，有 $G_{aa}=P_{aa}=p_a I_2$，因为对角块既是四元数块又是 Hermite 块。对 $u_i,u_j$ 分别微分一遍，再减去 (2) 的横向项，由 $G_{ba}=-G_{ab}^*$ 得
$$
         \langle X_i X_j-Y_iY_j\rangle
                =r_i r_j\mathbb E\sum_{a:i(a)=i,\ b:i(b)=j}p_a p_b .
                                                                    \tag{7}
$$
还有
$$
                D p_a p_b=\sqrt{D^{-a}D^{-b}},
$$
其中 $D^{-a}$ 表示删除整个槽的两行两列后的余子式。该式来自主子式互补公式，右边完全不含 $B_{ab}$。这使单边二次型可按同号荷控制。

具体地，在度数、场和每点总耦合有共同上界时，取 $q=e$ 仅在无向边 $e=ij$ 上有单位扭转。用 $\bar K(e)$ 记 (6) 左端恢复原投影平均后的值。以 $m_i$ 记原图磁化，有
$$
                    0\le \bar K(e)\le C\beta_{ij}m_i m_j .          \tag{8}
$$
对 (6) 的范数把每对槽分开，Cauchy 付 $d_i d_j$，其余是各 $p_a p_b\|B_{ab}\|^2_{\rm HS}$ 之和。由上式积分 $B_{ab}$ 可换成 $2c_{ij}$。再在端点 $i,j$ 各把场乘二，普通耦合按每个在此二点中的端点乘二，因而 $ij$ 本身乘四。在同一基准高斯下，矩阵 $U+B$ 左右同乘端点槽为 $\sqrt2$、其余为一的对角阵。于是 $D$ 乘 $4^{d_i+d_j}$，$p_a p_b$ 除四。用 $d_i d_j\le4^{d_i+d_j}$ 和 (7)，把带槽数的未归一化积分用改图的同号荷上界。三轴以外的作用和总配分的比值也各自有一致界。改图的同号荷至多为改图两磁化之积，且所改磁化分别至多为 $C m_i,C m_j$，沿用[相邻点同号荷的局部增边比较](../center/curvature.md#相邻点的同号荷)。这证明 (8)，还没有把单边界加强成整个曲率矩阵的算子范数界。

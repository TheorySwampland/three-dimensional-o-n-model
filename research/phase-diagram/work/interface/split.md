# 三分量中单独改变一轴的高斯内积

**研究推导，待复核。** 取[三分量条件图](quaternion.md)并要求底图二部。可将权写成一个逐样本非负多项式的平方。两份普通高斯表只部分相关时，仍是各向异性球面模型，只有一根轴的耦合减弱。把高斯平均拆成两步，可以同时读出固定的槽、普通高斯变量和两张独立的场重数表。

## 一份非负多项式

按二部号 $\sigma_i$ 分成正侧与负侧，在槽上取四元数 Hermite 阵
$$
              C=\begin{pmatrix}0&A\\ A^*&0\end{pmatrix},
           \qquad
              A_{ab}=\tfrac12\sqrt{c_{i(a)i(b)}}\,\omega_{ab}.
$$
$\omega_{ab}$ 是四个实坐标独立标准高斯的四元数，矩阵仍用其复块。与[实根余弦情形](chaos.md)不同，这里每个点用随机槽数 $d_i$，对角根为零。设
$$
       p(u;\omega)=\operatorname{Pf}[(U+\mathrm i C)J],
          \qquad J=\bigoplus_a
                    \begin{pmatrix}0&1\\-1&0\end{pmatrix}.
$$
分母权 $w_d=\prod_i [d_i!(3/2)_{d_i}]^{-1}$。以 $S$ 表示全部槽。则
$$
       p(u;\omega)=\sum_{I,J'\text{ 异侧},\ |I|=|J'|}
                      \det_{\mathbb H}(A_{I,J'}^*A_{I,J'})
                         \prod_{a\in S\setminus(I\cup J')} u_a .     \tag{1}
$$
$I$ 取正侧，$J'$ 取负侧，四元数半正定阵的 $\det_{\mathbb H}$ 用每个成对复本征值的一份相乘。确实 Pfaffian 展开中，每个未选对角标量的槽必须贡献两根跨侧腿，故两侧槽数相同。选定这些槽后，所得系数的平方是交叉块行列式，等于 $\det_{\mathbb H}(A_{I,J'}^*A_{I,J'})^2$。符号可由把此子块取成单位阵求出，因为平方恒等式在实多项式环中成立，且单位阵时各独立槽对给 $u_a u_b+1$。故实正场时 $p>0$。

这里 $\mathrm iC$ 经一侧乘固定相位的逐侧酉共轭，变成[三分量公式 (1)](quaternion.md#结论)中的反 Hermite 四元数阵，或其同律版本。因此 $p^2$ 正是该式的随机分子。完全独立的两份矩阵则各自只留下普通部分匹配的权。也可直接用[块 Laplace 恒等式 (2)](chaos.md#分解高斯协方差)，对每个 $e=ij$，
$$
          \Delta_{\omega_e}p
                  =2c_e \partial_{u_i}\partial_{u_j}p .              \tag{2}
$$
左边是在属于底边 $e$ 的全部标准高斯坐标上求和。故单份高斯积分给
$$
           \mathbb E_0 p=\exp\left(\sum_{ij} c_{ij}
                           \partial_{u_i}\partial_{u_j}\right)
                                      \prod_i u_i^{d_i}.
$$
此处及下文 $ij$ 在指数中按无向边计一次。

## 相关两份

记剩余三轴的单位自旋为 $(x_i,y_i,z_i)$，置
$$
                \zeta_i=x_i+\mathrm i\sigma_i z_i .
$$
对两份点参数 $u,v$ 和任意边表 $-1\le t_e\le1$，取标准高斯表 $\omega,\omega'$，相应坐标相关 $t_e$。则
$$
 \boxed{\quad
  \sum_d w_d\,\mathbb E_0[p(u;\omega)p(v;\omega')]
        =\int \exp\left(
            \sum_i[u_i\zeta_i+v_i\bar\zeta_i]+
            \sum_{ij}2c_{ij}[x_i x_j+z_i z_j+t_{ij}y_i y_j]\right)
                              \prod_i d\sigma(s_i).
 \quad}                                                           \tag{3}
$$
这里没有在第二份参数取复共轭。等轴时 $t_e=1$、$u=v$ 就是原条件配分。

先说明共同矩阵、两份场不同的情形。在[三分量积分](quaternion.md#每条普通边上的高斯积分)的实四维槽上，取第一轴和第三轴的参数 $l_i,w_i$，对应 $2l_i x_i+2w_i z_i$。直接使用[实根表示的普通块积分](cosine.md#非对角块与正性)，不用任何对角根，在槽数上按 $w_d$ 求和。三轴的符号于是为 $(+,+,-)$，由各点 $z_i\mapsto\sigma_i z_i$ 还原。把 $\mathcal A=U_l L_1+L_3(U_w-C)$ 左乘 $-L_1$ 再分解到 $L_2$ 的两个空间，得
$$
       \det\mathcal A=\det(U_l+\mathrm i(C-U_w))
                          \det(U_l-\mathrm i(C-U_w)).
$$
用二部号把第二项交换块的负号去掉，开 Pfaffian 得 $p(l-\mathrm i w;\omega)p(l+\mathrm i w;\omega)$。符号由正纵场无第三轴场时确定。于是令 $l=(u+v)/2$、$w=\mathrm i(u-v)/2$ 就给 (3) 的共同矩阵情形。

给定任意 $t$，先取 $0\le t_e\le1$。将 $\omega_e$ 拆成 $\sqrt{t_e}$ 倍的公共表和 $\sqrt{1-t_e}$ 倍的私有表，另一份共用公共表，私有表独立。按 (2)，先平均两份私有表分别作用
$$
        \exp\sum_{ij}c_{ij}(1-t_{ij})\partial_{u_i}\partial_{u_j},
          \qquad
        \exp\sum_{ij}c_{ij}(1-t_{ij})\partial_{v_i}\partial_{v_j}.
$$
公共表给所有边按 $t_{ij}c_{ij}$ 取的原三轴积分，两组导数再给
$$
           \zeta_i\zeta_j+\bar\zeta_i\bar\zeta_j
                              =2(x_i x_j+z_i z_j)
$$
的相应权。这样只有 $Y$ 轴保持减弱。所有恒等式可先固定槽数看，等同于逐点取球面指数展开中腿数恰为 $2d_i$ 的项。按 $d$ 求和由绝对指数级数支配，故可逐次取系数，并把关于 $t$ 的各有限多项式恒等式延拓到负值。

## 两层场重数

固定 $0\le t_e\le1$，保留公共表 $\eta$，记其中的单份平均为
$$
    q(u;\eta)=
       \exp\left(\sum_{ij}c_{ij}(1-t_{ij})
                 \partial_{u_i}\partial_{u_j}\right)
                       p(u;\sqrt t\,\eta).
$$
(1) 和上式均有逐样本非负系数。先按 $w_d q(u;\eta)^2$ 重权，再在每份 $q$ 中按单项式权独立抽取场重数 $k$。取 $u_i>0$，$\lambda$ 为任意实列表，则 (3) 给
$$
 \begin{aligned}
        \langle x_i\rangle &=\mathbb E k_i/u_i,\\
        \tfrac12\sum_{i,j}4u_i u_j \langle z_i z_j\rangle
                                   (\lambda_i-\lambda_j)^2
              &=2\mathbb E\operatorname{Var}
                      \left(\sum_i\sigma_i k_i\lambda_i\,\middle|\,d,\eta\right).
 \end{aligned}                                                      \tag{4}
$$
期望和角响应均对应 (3) 的 $u=v$。具体将两侧点场分别换成 $u_i e^{\pm s\sigma_i\lambda_i}$，逐记录的一阶项抵消，二阶正是两份条件方差之和。原图的 $XZ$ 作用仍各向同性，所以可作共同转轴。即使 $t=0$，(4) 也保留随机槽数，只是没有公共高斯表。

## 横向流的混沌次数

若把 $p(u;\omega)$ 在各底边的标准高斯变量上作 Hermite 正交分解，仍记各底边次数 $n$ 的投影为 $\mathcal P_n$。令 $Z$ 为各向同性时的配分。则在相同实场下，
$$
   \frac1Z\sum_d w_d\,\mathbb E_0 |\mathcal P_n p(u;\omega)|^2
       = \left\langle \exp\left(-\sum_{ij}2c_{ij}y_i y_j\right)
                        \prod_{ij}\frac{(2c_{ij}y_i y_j)^{n_{ij}}}{n_{ij}!}
         \right\rangle .
$$
这是 (3) 的 $t^n$ 系数。如[圆周情形](chaos.md#多项式的等距映射)，给定 $x,z$，右边在 $y$ 的符号求和后只剩偶流。这里的等式不涉及热力学极限。

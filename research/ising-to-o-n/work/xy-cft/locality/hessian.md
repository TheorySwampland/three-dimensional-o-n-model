# 特殊共形信息的 Hessian 与最优表的角向光滑性

**研究推导，待复核。** 采用[去掉柱曲率后的有限报告判据](noheat.md)。三维最近邻临界自由 XY 伸缩协变磁场，二点无接触、$1/2<\Delta<3/2$。以 $D$ 表原点为心的单位球。固定有限行数 $d$，$F:\mathbb R^d\to\mathcal H(D)$，写 $J_e(F)$ 为速度 $K_e$ 的 Fisher 信息。允许 $e$ 取任意向量，故 $J_e$ 关于 $e$ 二次。令
$$
                   C=F^* F,\qquad \Sigma=F^* B_F F ,
$$
其中 $B_F$ 是[边际二次型](noheat.md#边际信息与梯度)。在窗表 Hilbert 空间上，把 Hessian 与其对应的自伴算子等同。则
$$
           \boxed{\quad
                    D^2 J_e(F)[G]=-2G\Sigma+\mathcal K_F[G],
                     \qquad \mathcal K_F\ \text{为紧算子}.
                 \quad}                                            \tag{1}
$$
特别地，若 $F$ 是总信号方差 $A$ 下的最优表且 $J_e(F)>0$，则最优表的角向轨道 $R\mapsto U_R F$ 在 Hilbert–Schmidt 范数中为 $C^\infty$。这里 $U_R f=f(R^{-1}\cdot)$ 是空间旋转的作用。未声称最优表沿球面法向具有相同光滑性。

## 弱方向的二次项

设 $G_j$ 在窗表空间中有界且弱趋零。对任意固定实 $t$，按[保留独立信号的比较](noheat.md#保留独立信号的弱极限比较)的证明，$J_e(F+tG_j)$ 与如下实验的信息之差趋零。在 $F$ 的原报告上再加
$t X'_j$，其中 $X'_j$ 为独立磁场产生的 $G_j$ 信号，且这份信号不随特殊共形速度变形。两边关于 $t$ 有一致的三阶导数界，仍由[参数估计](parameter.md)给出，独立实验只须把第二表信号保留不动，同轴推前的特征函数上界仍适用。故在零点的二阶导数之差也趋零，先作固定步长的中心差商再让步长趋零即可。

在独立实验中，普通密度与特殊共形导数关于报告的 Fourier 变换为
$$
         e^{-|u|^2/2}\chi(Fu)\chi(tG_j u),\qquad
                     e^{-|u|^2/2}B(Fu)\chi(t G_j u).
$$
$B$ 为[实特征函数的特殊共形导数](diffuse.md)。故两者关于 $t$ 的零至二阶导数与将 $X'_j$ 换成同协方差高斯向量后的完全相同。密度及导数可按[衰减分层 (5)](damping.md#两个实参数)在一阶中微分，因而 Fourier 唯一性即给这些系数相等。信息的二阶导数也相同，因[分母微分](parameter.md#处理分母的导数)已允许逐次使用商法则。换成高斯的实验也满足全部估计，只增加一枚独立高斯信号。

记 $C_j=G_j^*G_j$，将合并后的高斯噪声白化，该实验的信息为
$$
                J_e\left(F(I+t^2 C_j)^{-1/2}\right).
$$
按[精确梯度 (1)](noheat.md)求二阶导数，得到
$$
                D^2J_e(F)[G_j,G_j]+2\operatorname{Tr}(\Sigma C_j)
                                                \longrightarrow0 .
$$
自伴算子在每个有界弱零列上的二次型趋零即为紧算子，否则取某个远离零的正或负谱区间中的正交列。故有 (1)。这个结论在给定的 $d$ 行空间中成立。

## 临界表的有限维图

设 $|e|=1$，$F$ 为正值最优表。由[重分预算 (1)](finite.md#在最优表中重分预算)，
$$
          B_F F=\lambda F,\qquad \lambda=\|B_F\|>0,\qquad
          \Sigma=\lambda C .
$$
故 $\nabla J_e(F)=2\lambda F$，且 $\|F\|_{\rm HS}^2=A$。考虑带方向参数 $e'$ 的方程
$$
     \mathcal G(F',\lambda';e')
        =\big(\nabla J_{e'}(F')-2\lambda' F',\,
                                A-\|F'\|_{\rm HS}^2\big)=0 .
$$
它是光滑映射，因为[窗表上的统一光滑性](noheat.md#有限表的一致光滑性)且 $J_{e'}$ 关于方向为二次型。对 $(F',\lambda')$ 的微分在当前解为自伴算子
$$
            L(G,\ell)=
               \big(-2\lambda G(I+C)+\mathcal K_F[G]-2\ell F,\,
                                  -2\langle F,G\rangle_{\rm HS}\big).
$$
它与可逆算子 $(G,\ell)\mapsto(-2\lambda G(I+C),\ell)$ 只差紧算子，因此核 $V$ 有限维且值域闭，等于 $V^\perp$。可直接看到，若在核的正交补上无正下界，就有单位列像趋零；紧扰动有收敛子列，可逆部分于是迫使原列也收敛，极限将是核中正交于核的单位向量。用同一论证于核中正交列即得有限维。

选 $\dim V$ 个标量线性坐标组成 $\pi$，使 $\pi$ 限于 $V$ 是同构。坐标可以只从 $\lambda'$ 和与固定光滑紧支窗表的 Hilbert–Schmidt 内积中选，因为这些泛函分点。则
$$
    (F',\lambda')\longmapsto
           \left(\operatorname{Proj}_{V^\perp}
                     \mathcal G(F',\lambda';e'),\ \pi(F',\lambda')\right)
$$
在原解的微分为同构。由带参逆函数定理，附近全部解由 $e'$ 与有限个坐标 $\pi(F',\lambda')$ 光滑地给出。这里是包含全部解的一张光滑图，未声称每组有限坐标都给出解。

## 旋转作用

$J_{R e}(U_R F)=J_e(F)$，由旋转协变且预算不变。故 $(U_R F,\lambda;R e)$ 仍为解。$R$ 趋近恒等时，窗表在范数中连续，而 $\pi(U_R F,\lambda)$ 甚至光滑。后者只须把旋转放到固定光滑测试上。代入上节的图，得到 $R\mapsto U_R F$ 的范数光滑性。由群作用传至所有旋转。换言之，每一枚窗经过任意多个角动量生成元后仍在 $\mathcal H(D)$。

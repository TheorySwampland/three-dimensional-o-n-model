# 单层矩的颜色分解与双层矩阵的谱

**研究推导，待复核。** 取[非主次数](../trace/occupation.md#正次数测度)的 $N=3,4$、三维方窗、二点平方尾、$d\to0$ 和收敛子列。记
$$
 \tau=\eta^2,\quad G_n=\mathbb E Y^{\otimes n},\quad
 P=I-vv^{\mathsf T},\qquad
 T_R=\tau\sum_i Y_i{Y'_i}^{\mathsf T},\quad
 V_R=\eta M,\quad V'_R=\eta M'.
$$
记 $R_R=T_R-V_R{V'_R}^{\mathsf T}$，下文极限用 $T,V$ 和 $R_0=T-VV^{\mathsf T}$，$S=\operatorname{tr}T,\ H=\operatorname{tr}R_0$。测度单位是 $(\eta/D)^N e^W$，极限为 $\mu_*+\rho$，主项有 $T=VV^{\mathsf T}$，余项有 $H>0$。两个矩阵 $T,R_0$ 在极限中都半正定。

## 两份杨图

把单层 $n$ 阶矩 $G_n$ 看成以位置表为行、颜色表为列的矩阵，用 Frobenius 范数。对 $a=n-m$，在前 $a$ 个位置槽施加 $vv^{\mathsf T}$，后 $m$ 个施加 $P$，所得为 $G_{a,m}$。给颜色槽上的对称群 $S_n$ 及其子群 $S_m$（只置换最后 $m$ 个槽）各取不可约类型的正交投影，分别写作 $E_\lambda,E'_\xi$。标号是分拆，行长降序，补零到 $N$ 行。全群的中心投影与子群投影可交换。在 $(n,m,\lambda,\xi)$ 上放质量
$$
       \zeta_R=\frac{(\eta/D)^N}{a!\,m!}
              \|G_{a,m}E_\lambda E'_\xi\|_{\rm F}^2.               \tag{1}
$$
零阶用空图。由正交性，$(n,m)$ 的边缘正是[次数测度 (1)](../trace/occupation.md#正次数测度)。若只留 $n,\lambda$，则质量是
$(\eta/D)^N\|G_nE_\lambda\|_{\rm F}^2/n!$，因为可以同时重排位置与颜色槽再对空间正交分解求和。

只需不超过 $N$ 行，事实上 $\lambda$ 的每一行都为偶数。这可由[配对展开](../trace/blocks.md#交替圈)和[配对 Gram 矩阵](paint.md#配对矩阵)看出。子图 $\xi$ 只需通常的分支法则，未必偶行。另有
$$
                0\le b:=n-\lambda_1\le m.                        \tag{2}
$$
确实 $G_{a,m}$ 在前 $a$ 个颜色上完全对称，因为对应的位置都已投到同一向量。限制到 $S_a$ 有平凡类型，故 $\lambda$ 必含长 $a$ 的一行。下文用标准杨表基中的分支法则及 Jucys–Murphy 元
$J_j=\sum_{i<j}(i\,j)$ 的对角公式，其表上读数为含 $j$ 的格子的列号减行号，见 [Matsumoto，§4，式 (4.1) 之前](https://arxiv.org/pdf/1001.2345#page=10)。

**定理。** 以 $\operatorname{eig}$ 表降序排列的全部特征值。在 (1) 的有限测度下有联合收敛
$$
 \boxed{\quad
     (\tau n,\tau m,\tau\lambda,\tau\xi)
       \ \Longrightarrow\
      (S,H,\operatorname{eig}T,\operatorname{eig}R_0)_{\#}
                          (\mu_*+\rho).
       \quad}                                                       \tag{3}
$$
这里左边表示推前。特别 $\tau b$ 在主项上为零，在余项上严格正。三分量时余项甚至要求第三行也有正的缩放极限。下一页[有限行长](finite.md)会把 $b$ 在主项上精确到整数尺度。

## 用互不相交的轮换读幂和

对 $k\ge2$ 令 $C_k^{(n)}$ 为所有有序相异 $k$ 元组对应的 $k$ 轮换之和（每个轮换计 $k$ 次），$C_1^{(n)}=nI$。在 $\lambda$ 型上其读数为
$$
           \sum_i\lambda_i^k+O_{N,k}((1+n)^{k-1}).                \tag{4}
$$
事实上 $k\sum_{j\le n}J_j^{k-1}$ 的展开中，取 $k-1$ 个不同的小标号，得到以 $j$ 为最大标号的全部轮换，各有系数 $k$。其余项至多 $O_k((1+n)^{k-1})$ 个，各为等距算子。用对角公式沿每行作幂和，得
$k\sum_{i=1}^N\sum_{j=1}^{\lambda_i}(j-i)^{k-1}=\sum_i\lambda_i^k+O_{N,k}((1+n)^{k-1})$。对后 $m$ 个位置的子群同理。

任取有限多个全群和子群的幂和之积，次数表分别为 $(k_j)$、$(h_i)$，总次数为 $p$，各行长都先乘 $\tau$。按 (4)，将它们换成 (1) 中对应的中心算子乘积并乘 $\tau^p$，再抛去不同轮换间重用标签的项，积分总误差趋零。两处误差均至多常数乘
$\tau^p \int(1+n)^{p-1}\,d\zeta_R$。这里 $\tau n$ 有一致小指数矩，来自[矩阵极限](../planes/pressure.md#矩阵极限)中略超极点的上界。空积直接处理。

剩余的轮换互不相交。按 (1) 重新求和，可得
$$
  (\eta/D)^N\mathbb E\left[e^W
       \prod_j\operatorname{tr}(T_R^{k_j})
       \prod_i\operatorname{tr}(R_R^{h_i})\right].                \tag{5}
$$
具体而言，每个全群轮换的每个标签可分配在前 $a$ 或后 $m$ 个槽中，子群标签只能选后者。若共用了 $u$ 个前槽和 $w$ 个后槽，则选择数为
$a^{\underline u}m^{\underline w}$，横线表示下降阶乘。消去阶乘后，未用槽求和给 $e^U e^{W-U}$。前后槽内的两层颜色矩阵分别为 $V_R{V'_R}^{\mathsf T}$ 与 $R_R$，已把 $\tau$ 分给每个标签。每轮的颜色收缩按轮换次序取矩阵乘积的迹。全群标签逐个求和换成 $T_R$，即得 (5)。

由[联合矩估计](../planes/pressure.md#只需余迹在极点尺度下消失)，(5) 收敛到所述极限的幂和乘积积分。为说明这些矩确定有序行长律，可把两种行长分别独立均匀重排。重排后的普通混合矩都是两组分别对称的多项式积分，可用幂和表达。每个分量都被 $\tau n$ 控制，右边各特征值都被 $S$ 控制，故重排后的律有小指数矩，混合矩确定该律。排序回去并对行长求和得到 (3)。

## 行长的两个尺度

由[非主次数 (3)](../trace/occupation.md#正次数测度)及 (2)，$m$ 有限的质量全部在 $\tau b=0$。由 (3) 和[余项的秩限制](../planes/pressure.md#额外质量的秩)，$\tau b=0$ 的总极限质量恰为 $\mu_*(1)$，已被有限 $m$ 用尽。故在把 $b,m$ 也作为带一点紧化的整数加入的每个联合极限中，$m=\infty$ 蕴含 $\lim\tau b>0$，从而 $b=\infty$。特别地，
$$
 \lim_{\epsilon\downarrow0}\lim_{J\to\infty}\limsup_R
          \zeta_R\{J<b\le\epsilon n\}=0 .                         \tag{6}
$$
对闭集 $b\ge J,\ \tau b\le\epsilon\tau n$ 取上极限，再作两个单调极限即可。这里没有任何逐个 $n$ 的极限断言。

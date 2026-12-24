# 给定净次数后的一次场重数递减

**研究推导，待复核。** 这给出正场横向核的一个逐记录可逆 Markov 核，以及把一单位从该点送到这个核的流。其边能量矩阵逐记录由同一份条件赋值的协方差控制。没有预设角模型的原始长路配对。

## 记号与结论

取有限连通铁磁图，单位球面 $N\ge2$，取前两分量 $X_i+\mathrm iY_i=r_i e^{\mathrm i\theta_i}$，剩余分量为 $V_i$。实场 $h_i X_i$， $h_i>0$。每条无向边定向一次，$d_e=\delta_i-\delta_j$ 对应 $e=(i,j)$，散度矩阵 $D$ 的第 $e$ 列为 $d_e$。给定全部 $V$，$r_i>0$ 几乎必然，置
$$
 t_e=\beta_e r_i r_j/2,\qquad u_i=h_i r_i/2 ,
$$
并作[单向场展开](shift.md#有限角系数的相邻比较)
$$
    A_b(u)=[z^b]\exp\left\{
          \sum_{e=(i,j)}\tfrac{t_e}2(z_i/z_j+z_j/z_i)+\sum_i u_i z_i\right\}.
$$
此时 $b$ 的条件律正比于 $A_b(u)^2$。记 $P$ 为 $V,b$ 的联合律。给定此记录，取一份赋值 $n,k$，普通边赋值 $n_e\in\mathbb Z$ 权 $I_{|n_e|}(t_e)$，场重数 $k_i\ge0$ 权 $u_i^{k_i}/k_i!$，满足
$$
                           Dn+k=b .
$$
在以下计算中允许平行边，且只要求正强度的普通边连通。每份条件赋值的权按乘积归一，称条件律为 $\mathbb P_b$，期望 $\mathbb E_b$，协方差 $\operatorname{Cov}_b$。

写 $B=\sum_i b_i=\sum_i k_i$，$a_i=\mathbb E_b k_i$，$L=\operatorname{diag}(a_i)$。当 $B\ge1$ 时全部 $a_i>0$，定义
$$
 H_{ij}=a_j-\mathbb E_{b-\delta_i} k_j,\qquad
 F_{ei}=\mathbb E_b n_e-\mathbb E_{b-\delta_i} n_e,\qquad
 C=L-\operatorname{Cov}_b(k).
$$
有
$$
 \boxed{\qquad
    H_{ij}\ge0,\quad H\mathbf1=\mathbf1,\quad
    LH=C=C^{\mathsf T},\quad
    \frac{aa^{\mathsf T}}{B}\preceq C\preceq L .
 \qquad}                                                           \tag{1}
$$
故 $H$ 是以 $a$ 为可逆测度的 Markov 核，在此空间的谱落在 $[0,1]$。$F_{\cdot i}$ 把从 $i$ 起的一单位运到 $H_{i\cdot}$，并满足
$$
 \boxed{\qquad
     DF=I-H^{\mathsf T},\qquad
     FL=-\operatorname{Cov}_b(n,k)=\operatorname{Cov}_b(n)D^{\mathsf T},
        \qquad
     FLF^{\mathsf T}\preceq\operatorname{Cov}_b(n).
 \qquad}                                                           \tag{2}
$$
$B=0$ 时 $a=0$、$C=0$，为下文的平均可置 $H=I,F=0$。这里 $\preceq$ 为实对称矩阵的二次型序。

令 $\langle\cdot\rangle$ 表示原自旋期望，$m_i=\langle X_i\rangle$、$T_{ij}=\langle Y_iY_j\rangle$。则
$$
 \boxed{\quad
   \mathbb E_P a_i=\frac{h_i m_i}{2},\qquad
   \mathbb E_P[a_i H_{ij}]=\frac{h_i h_j}2 T_{ij}.
 \quad}                                                             \tag{3}
$$
所以若把记录律按 $a_i$ 重权，逐记录的这一行平均后正是 $h_jT_{ij}/m_i$。这里是一次平均，迭代 $H$ 时仍需保留原记录。普通边协方差的均值也有精确式，
$$
 \boxed{\quad
     2\mathbb E_P\operatorname{Cov}_b(n)=\mathcal K,\qquad
       \mathcal K_{ef}=\mathbf1_{e=f}\,\beta_e
       \langle r_i r_j\cos(\theta_i-\theta_j)\rangle
                            -\langle J_e J_f\rangle,
 \quad}                                                             \tag{4}
$$
其中 $J_e=\beta_e r_i r_j\sin(\theta_i-\theta_j)$。$\mathcal K$ 是只对普通边加角偏移时负对数配分的 Hessian。特别地，$D\mathcal K D^{\mathsf T}=\operatorname{diag}(h_i m_i)-\operatorname{diag}(h_i)T\operatorname{diag}(h_i)$ 也由 (1)–(4) 直接得到。

## 条件场重数的稳定性

$A_b(u)$ 是 $u$ 的 $B$ 次齐次实稳定多项式，即所有 $u_i$ 同在开上半平面时不消失。为此将 $A_b(u)$ 中的 $u$ 换成 $-u$，把各指数 $e^y$ 用 $(1+y/M)^M$ 逼近。清除 $z$ 中负幂后，普通边因子成为正系数线性式的幂，场因子成为 $(1-u_i z_i/M)^M$。所有变量在开上半平面时乘积不为零，因为两开上半平面数的积不可能为正实数。取指定 $z$ 系数使用逐变量求导再置零，保持实稳定或得零，证明见[同号移荷](shift.md#有限角系数的相邻比较)。在 $u$ 紧集上一致收敛由 $|z_i|=1$ 上的指数逼近给出，因此完整系数按 Hurwitz 也稳定，或恒为零。对 $B\ge0$，连通性保证非零。$A_b(-u)=(-1)^B A_b(u)$，故结论成立。

下文令 $A=A_b$，$A_i=\partial_{u_i} A=A_{b-\delta_i}$、$A_{ij}=\partial_{u_i}\partial_{u_j} A$。由降阶乘，
$$
   a_i=u_i A_i/A,\qquad
   C_{ij}=u_i u_j(A_i A_j/A^2-A_{ij}/A)=a_i H_{ij}.
$$
所有项非负，这是[有限系数同号比较 (3)](shift.md#有限角系数的相邻比较)，或直接由刚才的实稳定性取对数混合导数。因总次数确定，$C\mathbf1=a$。

为核对半正定下界，固定实向量 $v$，$t\mapsto A(v+t u)$ 有 $B$ 个实根，最高次系数 $A(u)>0$，由实稳定和实系数即得。齐次性给
$$
           A(u+s v)/A(u)=\prod_{\ell=1}^B(1+s\lambda_\ell),
                         \qquad \lambda_\ell\in\mathbb R .
$$
故 $-\partial_s^2\log A(u+s v)|_{s=0}=\sum\lambda_\ell^2\ge(\sum\lambda_\ell)^2/B$。取 $v_i=u_i x_i$，得 $x^{\mathsf T}Cx\ge(a\cdot x)^2/B$。上界来自协方差非负。

## 传送一枚重数

在 $\mathbb P_b$ 下按 $k_i/a_i$ 重权，再把第 $i$ 处场重数减一，剩余赋值具有 $\mathbb P_{b-\delta_i}$ 的律。这只是消去一个阶乘。取普通边条件均值得 $FL=-\operatorname{Cov}_b(n,k)$，而 $Dn+k=b$ 给 (2) 中间等式及散度式。对任意实列 $t$，条件 Cauchy 或方差投影与 $\operatorname{Cov}_b(k)\preceq L$ 给
$$
  \begin{aligned}
    t^{\mathsf T}FLF^{\mathsf T} t
       &=\sup_v\{2\operatorname{Cov}_b(t\cdot n,v\cdot k)-v^{\mathsf T}Lv\}\\
       &\le\operatorname{Var}_b(t\cdot n).
  \end{aligned}
$$
不要求给所有边同时选一个实际重数递减的耦合。

## 原图上的平均

两份条件独立的相同赋值相乘并按 $b$ 求和，正好还原原自旋角权。由 $A_i,A_{ij}$ 的公式，
$$
 \begin{aligned}
   \mathbb E_P a_i a_j
       &=\frac{h_i h_j}4\langle X_iX_j+Y_iY_j\rangle,\\
   \mathbb E_P\big[a_i a_j-C_{ij}\big]
       &=\frac{h_i h_j}4\langle X_iX_j-Y_iY_j\rangle .
 \end{aligned}
$$
首式在两份赋值中各降一次，次式在同一份赋值中降两次。一次同理，得到 (3)。对 $B=0$ 时 $a_i a_j$ 的取法与移位求和一致，因为所有 $A_{b-\delta_i}$ 都为零。

在两份赋值 $n,n'$ 下，$\mathbb E_P\operatorname{Cov}_b(n)=\tfrac12\mathbb E[(n-n')(n-n')^{\mathsf T}]$。对全部普通边加偏角表 $s$，配分比按两份展开恰为 $\mathbb E e^{\mathrm i s\cdot(n-n')}$，因为第一份和共轭份的角差相反。直接求二次导数即得 (4)。

## 对场的一次与两次采样

另有两个不用新核的解释。给任意点集 $U$，$\sum_{j\in U}k_j$ 给定记录后的律是至多 $B$ 个独立 Bernoulli 变量之和。事实上固定 $U$ 外的 $u$，把 $U$ 内的 $u$ 同乘一个变量，所得概率生成函数只含非负系数且根全为非正实数，按一次式因子归一即可。因而在某个 $i$ 发生一次条件减数时，各集合的平均损失不超过一，也正是 (1) 给出的行和。

在 $B\ge1$ 时，从一个记录按 $a_i/B$ 选位置。再独立选一次，同处的条件概率是 $\sum_i a_i^2/B^2$。若先选择 $i$ 再按 $H$ 选 $j$，同处概率改为 $\sum_i C_{ii}/B$，由 (1) 不小于前者。均匀场下有
$$
  \frac{\mathbb E_P\sum_i C_{ii}}{\mathbb E_P B}
             =h\,\frac{\sum_i T_{ii}}{\sum_i m_i}.
$$
这是按 $B$ 重权后用 $H$ 的同点概率。它不把原来两次独立的位置看作 $H$ 的连续两步。

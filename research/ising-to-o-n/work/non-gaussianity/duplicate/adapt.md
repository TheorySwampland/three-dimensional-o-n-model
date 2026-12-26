# 振幅依赖的空间转角和不交轴的交叉项

**研究推导，待复核。** 在[可见坐标的投影旋转流](../fock/current.md)中允许空间转角读取全体平面平方振幅。用伴随算子的双线性式先抵消全部对角项。另计算同一份自旋上两组不相交隐藏轴的交叉内积，交叉项的长距离部分恰好为零。

## 有限图的任意角度

取零场有限铁磁 $O(N)$ 单位球面图，$N\ge3$。给出前 $N-2$ 根轴的全部真实坐标 $V_i$，置
$$
       X_i=V_i^1,\quad q_i=1-|V_i|^2,\quad
          z_i=s_i^{N-1}+\mathrm i s_i^N,\quad Z_i=\Re z_i .
$$
取非负表 $w$，沿用所引文的
$$
 \begin{aligned}
    L_i&=\mathbb E[Z_i Z_w\mid V],\quad
      K_{ij}=\mathbb E[X_iX_j\mid q],\quad
          C_{ij}=\partial_i\partial_j\log{\cal Z}(q),\\
    G_i&=w_i X_i+\sum_j J_{ij}(X_i L_j-X_j L_i).
 \end{aligned}
$$
$\mathcal Z$ 为隐藏角图配分，$\partial_i=\partial_{q_i}$，$D_i=\partial_{X_i}$ 直接取可见坐标。$D_i^*$ 为可见律的伴随。任取 $q$ 上光滑实向量 $\psi$，定义
$$
             P(\psi)=\sum_i D_i^*(\psi_i L_i)
               =\sum_i\big(\psi_i G_i+2X_i L_i\partial_i\psi_i\big).
$$
有 $\mathbb E P(\psi)=0$，每个确定实表 $v$ 满足
$$
          \mathbb E[P(\psi) X_v]=\sum_i v_i\mathbb E[\psi_i L_i].
                                                                    \tag{1}
$$
再有完全消去对角后的恒等式
$$
 \boxed{\begin{aligned}
  \mathbb E P(\psi)^2
   ={}&\sum_i w_i\mathbb E[\psi_i^2 L_i]\\
      &+\tfrac12\sum_{i\ne j}\mathbb E(\psi_i-\psi_j)^2
            \big[J_{ij} L_i L_j+
                4K_{ij}(L_i L_j C_{ij}-\partial_j L_i\partial_i L_j)\big]\\
      &+4\sum_{i,j}\mathbb E K_{ij}\big[
                  2(\psi_j-\psi_i)L_i\partial_j\psi_i\,\partial_i L_j
                              +L_i L_j\partial_j\psi_i\,\partial_i\psi_j
                                             \big].
 \end{aligned}}                                                     \tag{2}
$$
末行的求和包括 $i=j$。例如对预定实角 $u$ 和对称实表 $a_{ij}$ 取
$$
       \psi_i=u_i+\sum_j a_{ij}(u_i-u_j)(q_j-2/N).
$$
则 $\partial_i\psi_i=0$，末行最后一项为
$$
            -4\sum_{i,j}a_{ij}^2(u_i-u_j)^2
                                      \mathbb E[K_{ij} L_i L_j]\le0.
$$
这个符号只适用于该项，前一行的随机角差也随 $a$ 变化。

证明由所引文 (2)，$G_i=D_i^*L_i$，且 $\sum_i G_i=X_w$。对 $A_i,B_i$ 各自为 $L_i$ 乘任意可见光滑函数时，
$$
 \mathbb E\left[\left(\sum_iD_i^* A_i\right)
                           \left(\sum_j D_j^* B_j\right)\right]
     =\sum_{ij}\mathbb E[
                 (D_j A_i)(D_i B_j)-A_iB_j D_iD_j\log p(V)],
$$
其中 $p(V)$ 为可见联合密度。确实先将 $D_i$ 移至右侧，使用 $[D_i,D_j^*]=-D_iD_j\log p$，再将 $D_j$ 移回。边界项由 $q_j=0$ 时的 $L_j=0$ 消失，第二次分部在 $i=j$ 时由 $A_i$ 消去，其余由 $D_i B_j$ 消去。对上式分别取
$$
        (A_i,B_j)=(\psi_i L_i,\psi_j L_j),\qquad
                   (\psi_i^2 L_i,L_j).
$$
后者左侧由 (1) 是 (2) 首行。右侧相减，把 $D_i L_j=-2X_i\partial_i L_j$ 和 $\psi$ 的同一式代入。对 $i\ne j$，$D_iD_j\log p=J_{ij}+4X_iX_j C_{ij}$。交换两求和变量，对 $q$ 取条件均值，即得所述结果。

## 隐藏不同的色子空间

保留可见实轴 $X$。取两个非零且相互正交的子空间 $A,B\subset X^\perp$。特别允许 $N=3$ 时各取一个实轴。取 $a\in A$ 为单位向量，$s_i^a=a\cdot s_i$，沿 $a$ 的磁窗记为 $s_w^a$。置
$$
  L_i^A=\mathbb E[s_i^a s_w^a\mid (P_{A^\perp}s)_\mathrm{all}],\qquad
  F_A(u)=\sum_{i,j} J_{ij}(u_i-u_j) X_i L_j^A .
$$
这里 $u$ 是确定实表，$u_i w_i=0$。给出正交补后，$L_i^A$ 只依赖整张平方长度 $|P_A s_i|^2$，不依赖 $a$ 的选择。$B$ 用同一窗 $w$，角表 $v$ 也与 $w$ 逐点互斥。则在同一零场样本中，
$$
 \boxed{\quad
   \mathbb E F_A(u) F_B(v)
      =\tfrac12\sum_{ij}J_{ij}(u_i-u_j)(v_i-v_j)
                             \mathbb E[s_i^a s_w^a s_j^b s_w^b],
  \qquad b\in B,\quad |b|=1 .
      \quad}                                                       \tag{3}
$$
实际上给出两块长度，两个方向图独立，故最后的磁矩等于 $\mathbb E L_i^A L_j^B$，并关于 $i,j$ 对称。

为证 (3)，让 $X_i$ 朝 $s_i^a$ 作局部转动。对只含 $X$ 和 $B$ 坐标的任意光滑实函数 $T$，用 $s_w^a T$ 乘转角 $u_i$ 分部积分，再对 $A^\perp$ 取条件期望，得到
$$
              \mathbb E[F_A(u)T]
                 =\sum_i u_i\mathbb E[L_i^A \partial_{X_i} T].
                                                                    \tag{4}
$$
这里偏导数固定 $B$。取 $T=F_B(v)$ 时 $L_j^B$ 不受这个导数作用，因它只读 $|P_B s|^2$，按各点球面偶矩可光滑延拓至零半径。由对称性即得 (3)。该证明不需先在可见球内取 Lebesgue 密度，也适用于隐藏恰好一根轴的情形。

## 红外振幅消失以后的投影

在[同一三维临界态](../fock/current.md#远磁窗给一份正底)，取该节的宽纪录 $3/2<\rho<2$。$w$ 与 $f$ 为相距 $R$ 的两个正体概率窗，各除以 $\sqrt{g_R}$，$u$ 在 $f$ 上为一、在 $w$ 上为零，支于第一窗附近的 $O(R)$ 盒，逐格差至多 $C/R$。有
$$
         \mathbb E[F_A(u) X_f]=\mathbb E[X_w X_f]\gtrsim1,\qquad
         \mathbb E F_A(u)F_B(u)\lesssim Rg_R=o(1).
                                                                    \tag{5}
$$
首式用 (4)。第二式用[交叉配对上界 (1)](../reconnect/emptyaxis.md#指定接法的二次型)，
$$
       0\le\mathbb E[s_i^a s_w^a s_j^b s_w^b]
                 \le\mathbb E[X_i X_w]\mathbb E[X_j X_w]
                 \lesssim g_R
$$
在参与求和的边上成立。最后用[磁红外振幅的消失](../summable/vanish.md)。如同所引的远磁窗估计，只需固定 $R$ 后取充分大的有限偶周期图，再送 $R$，不用选无限图的条件角态。

取 $C=A\oplus B$。按条件期望塔式，$F_A(u),F_B(u)$ 向 $C^\perp$ 上全部真实坐标的投影都等于 $F_C(u)$。所以
$$
           \mathbb E[(F_A-F_C)(F_B-F_C)]
                           =-\mathbb E F_C^2+o(1)\le-c .
$$
此处 $F_C$ 的正二阶下界来自 (4) 和 $X_f$ 的有界二阶矩。更一般地，若 $C$ 分成 $m$ 个两两正交的非零子空间 $A_j$，则
$$
          \sum_{j=1}^m\mathbb E F_{A_j}^2
                           \ \ge\ m^2\mathbb E F_C^2-o(1).
$$
对它们的平均作同一投影即可。这样 (5) 的交叉上界与单组中可能很大的平方项并不矛盾。上式只给出细分时必须产生的额外方差。

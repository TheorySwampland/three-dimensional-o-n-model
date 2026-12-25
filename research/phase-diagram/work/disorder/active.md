# 只看普通重数的事件与一支开箭

研究推导，待复核。有限铁磁球面图，$N\ge3$，度数和键强有固定上界，场 $h_i X_i$ 满足 $0\le h_i\le1$。用[开箭与净量](circulation.md)的记号。记普通边重数为 $k$，$M_i=\mu X_i$。给定有限边集 $D$，$V(D)$ 为其端点集，$e=ij$ 为一条普通边。事件 $A$ 只看 $(k_b)_{b\in D}$。另令各 $P_b$ 独立，服从均值 $2J_b$ 的 Poisson 律。

若 $A$ 对普通重数递增，则
$$
 \boxed{\quad
       \mathbb E[(a_{ij}+a_{ji})\mathbf1_A]
             \le C J_e
                 \Pr\{P+\mathbf1_e\in A\}
                     \sum_{v\in V(D)\cup\{i,j\}} M_v .
       \quad}                                                       \tag{1}
$$
此处 $\mathbf1_e$ 为重数表上在 $e$ 处的一。若 $A$ 没有单调性，也可将概率换成所有均值表 $0\le\lambda_b\le 2J_b$ 上的上确界。该式不允许让 $A$ 看箭头的配对。

## 选取普通箭

按[自旋量着色](../thermal/spinor.md#只读一份副本的一根随机箭)先固定内三轴外的全部坐标。记 $r_v$ 为内三轴投影模，$s_v^{(3)}$ 为该投影，第一坐标为 $X_v$。给定未染色的图和双射，读每支普通箭的符号，平均后恰为该箭属于开迹的指示。对于同一份普通边的两支箭，将两次读数相加。按 Pauli 矩阵反对易关系，指定的这一份在自旋积分中给出 $2J_e(X_i r_j+X_j r_i)$，未选各份的指数级数保持不变。对 $k_e$ 个可选编号求和，去掉已指定的这一份，得到
$$
 \begin{aligned}
   \mathbb E[(a_{ij}+a_{ji})\mathbf1_A]
        &= 2J_e\,\mu[(X_i r_j+X_j r_i)\,q(s)],\\
   q(s)&=\Pr\{P(s)+\mathbf1_e\in A\},\\
   P_b(s)&\sim\operatorname{Poisson}
           \left(J_b [r_v r_w+s_v^{(3)}\cdot s_w^{(3)}]\right)
                          \quad(b=vw).
 \end{aligned}                                                       \tag{2}
$$
最后一行给定全部自旋后相互独立。原投影图中的指数补偿在余下的求和中消去，因而 $\mu$ 是实际的球面模型。也可先固定普通重数，用[立体投影 (4)](stereo.md#自旋量的三个读数)读取净的正负色差，再用 Poisson 的标记公式。每个均值均在 $[0,2J_b]$，故 $q$ 由 (1) 的概率上界控制，记该上界为 $p$。

## 纵向符号

现在给定除第一坐标符号 $\sigma_v$ 外的一切自旋资料。剩下是边强 $J_b|X_v||X_w|$、场 $h_v|X_v|$ 的铁磁 Ising。对集合 $U=V(D)\cup\{i,j\}$ 内所有符号共同反号，$q$ 保持不变。故
$$
      |\langle \sigma_i q\rangle|
             \le p\sum_{v\in U}\langle\sigma_v\rangle .
$$
事实上在每条符号边及接正场点的边上，把因子写成正的常数乘
$1+(e^{2J'}-1)\mathbf1_{\{\text{同号}\}}$，其中 $J'$ 是相应强度。展开后不接场点的各连通分量符号独立公平。若 $U$ 中没有一点接到场点，把与 $U$ 相交的全部分量共同翻转便消去了左端的条件均值。每个点接到场点的概率正是该点符号均值。

还需去掉符号均值和真实自旋均值之间的差。给定除 $v$ 处的 $|X_v|$ 及相应缩放以外的一切无符号资料，保留 $X_v$ 以外那块的方向。单点条件律同无作用时的边缘密度比有统一上下界，所以 $|X_v|\ge 1/2$ 有统一正概率。上述 Ising 符号均值随 $|X_v|$ 不减，这是磁化对各条正边及正场的非负导数，亦可用相应的带场簇表示。于是对这一坐标用同向函数的非负协方差，有
$$
          \mu\langle\sigma_v\rangle\le C\mu[|X_v|\langle\sigma_v\rangle]
                                                   =C M_v .
$$
在 (2) 中分别对两项作此估计，得 (1)。

## 拆圈时只付已占据的圈

对一个简单圈 $\gamma$，$\ell_\gamma$ 记长度，令 $A_\gamma$ 为其每条边的重数至少为一。若指定边 $e$ 在 $\gamma$ 上，则
$$
    \mathbb E[(a_{ij}+a_{ji})\mathbf1_{A_\gamma}]
      \le C J_e\prod_{b\in\gamma\setminus\{e\}}(1-e^{-2J_b})
                   \sum_{v\in\gamma}M_v.                            \tag{3}
$$
用[按余箭拆圈 (1)](circulation.md#按任意一份拆圈上估)时，每个圈 $\gamma$ 的方差至多为 $C\ell_\gamma^2$ 乘该圈的边差平方和。在 $e$ 处，这种圈至多出现 $a_{ij}+a_{ji}$ 次，并且必须满足 $A_\gamma$。因此写
$$
     H_e=\sum_{\gamma\ni e}
              \ell_\gamma^2
              \prod_{b\in\gamma\setminus\{e\}}(1-e^{-2J_b})
                   \sum_{v\in\gamma}M_v ,
$$
其中遍历原图的无向简单圈，即有
$$
    \boxed{\quad
      {\cal D}(f)
           \le C\sum_{e=ij} J_e(M_i+M_j+H_e)(f_i-f_j)^2 .
           \quad}                                                  \tag{4}
$$

特别地，若每边所在的长 $l$ 简单圈数至多 $C_0\lambda^l$，且
$\lambda(1-e^{-2J_*})<1$，则
$$
    {\cal D}(f)\le C'\big(\max_i M_i\big)
                               \sum_{e=ij} J_e(f_i-f_j)^2 .
$$
常数还依赖度数、$J_*,C_0,\lambda,N$，对体积及场强一致。每边至多在一个简单圈上的图可取 $\lambda=1$，此处去掉了[角流估计](circulation.md#稀少的独立回路)用最大磁化表述时的对数。对临界附近的完整三维立方图，上述粗的 Poisson 比较不足以求和。式 (1) 本身允许对普通占据作更精确的检验。

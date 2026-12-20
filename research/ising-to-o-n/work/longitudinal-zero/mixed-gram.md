# 次数速度与整体旋转的交量

在[全纯四分量图](fock.md)中，不同速度可以有同一个总散度。一侧用非负次数速度，另一侧用整体旋转。所得交量只在两步以内非零，非对角元非正，而且只需一次磁化估计。下面进一步用转动恒等式把上界降到两点磁化的乘积。余下的是截断后的两个误差之间可能出现的负内积。

## 两个散度

沿用[单色端点](gram-current.md#单色端点)的二分图 $\mathcal A\sqcup\mathcal B$，每条边强 $J_{ij}=2b_{ij}\ge0$。全部外场 $h=l+r$ 沿 $T$，两列 $l,r\ge0$ 支撑不交，均在 $\mathcal B$。记
$$
            m_i=\mathbb E_\mu T_i=(Kh)_i,\quad
            m_i^a=(Ka)_i,\qquad K_{ij}=\mathbb E_\mu U_iU_j .
$$
对任意 $0\le a\le h$，令 $P_a=(a\cdot x)E$。全纯内积下文一律除以 $\mathcal Z$，写成 $[F,G]$，共轭取在左侧。使用 $i\in\mathcal B$ 的两组向量
$$
 X_i^a=D_{i,x}^* V_i^a,\quad
 V_i^a(p,q)=\phi_i^a(p+q)e(p,q),\qquad
 Y_i=2\big(D_{i,x}^*(y_i E)-D_{i,y}^*(x_i E)\big).
$$
$V_i^a(p,q)$ 是单项式系数，$\phi_i^a$ 是[逐次访问的非负解](fock.md#只读总次数的速度)。则
$$
   \sum_i X_i^a=P_a,\quad \sum_i Y_i=P_h,\qquad
          [X_i^a,P_d]=2d_i m_i^a,\quad [P_d,Y_i]=2d_i m_i             \tag{1}
$$
对 $\mathcal B$ 上实列 $d$ 成立，且 $[P_a,P_d]=2a^\mathsf T Kd$。第一式和第三式见[单色公式 (1)](gram-current.md#单色端点)。第四式用 $D_{i,y}P_d=0,\ D_{i,x}P_d=d_i E$。为看第二式，记 $N_k$ 为总次数算子。$Y_j$ 中的 $\partial^*$ 项相消，场项给 $h_jx_j E$，余下的乘法伴随项为
$$
   Y_j-h_jx_j E
      =2\sum_{k\in\mathcal A,\ i\in\mathcal B}
                  b_{jk}b_{ki}(N_k+2)^{-1}(x_j y_i-y_j x_i)E .          \tag{2}
$$
这里用了 $h_k=0$。在 $i,j$ 间反对称，故对 $j$ 求和为零。

## 非对角元

写 $G_{ij}^a=[X_i^a,Y_j]$。由 (1)，其行、列和分别为
$$
           \sum_j G_{ij}^a=2h_i m_i^a,\qquad
           \sum_i G_{ij}^a=2a_j m_j .                                \tag{3}
$$
特别 $G^h$ 两和相同。对 $i\ne j$ 置 $C_{ij}^a=-G_{ij}^a$。有
$$
 \boxed{\quad
 0\le C_{ij}^a\le
    4\sum_{k\in\mathcal A}b_{ik}b_{jk}\,m_i
                   \left(m_j+\sum_{s\in\mathcal B} b_{ks}m_s\right).
 \quad}                                                              \tag{4}
$$
不要求 $G^a$ 对称。特别 $C_{ij}^a$ 只经一个共同邻点传播。以 $p_k,q_k$ 为两种次数、$\nu_k=p_k+q_k$，置
$$
      c_k=\frac{q_k+1}{(\nu_k+1)(\nu_k+2)},\qquad
      d_k=\frac1{(\nu_k+1)(\nu_k+2)}
$$
为对角乘子。由[两步交换子 (2)](fock.md#梯度和至多两步的交换子)，
$$
 \tfrac12 C_{ij}^a=\sum_k b_{ik}b_{jk}
      \left([V_i^a,c_k y_j E]
             +\sum_s b_{ks}[V_i^a,d_k x_j x_k y_s E]\right).        \tag{5}
$$
确实 $D_{i,x}$ 打在 $y_j E,x_j E$ 上均为零，而
$[M_{k,x},M_{k,x}^*]=-c_k$，
$[M_{k,x},M_{k,y}^*]=d_k x_k\partial_{k,y}$，两个算子只在共同邻点出现。此处交换子用未归一的算子乘积之差。各全纯系数均非负，故 (5) 非负。两个对角乘子均至多为一，在上界中可去掉，也可把 $a$ 上调为 $h$。

下面给出两个上界，
$$
       0\le[V_i^h,x_j x_k y_s E]\le [V_i^h,y_s E]
            =2\mathbb E_\mu(T_iT_s-U_i U_s)\le 2m_i m_s .            \tag{6}
$$
先看等号。在 $[P_h,x_i y_s E]$ 中代 (1)，导数只留下 $[V_i^h,y_s E]$。按 $x$ 的两个实轴的共同旋转及 $Y$ 反射，此内积为 $2\mathbb E_\mu[(h\cdot U)U_i T_s]$。再把 $U,T$ 同时旋转，对 $U_iT_s$ 分部得到等号。最后一个不等号由[实向量场比较](../continuity/real-wick.md#被标记的一条路)给出。

为证第一个上界，按递推展开 $\phi_i^h$。任一条游走在点 $v$ 共付 $n_v$ 次分母，其中包括终点。于是标准全纯单项式模方被换为
$$
              \prod_v\frac{p_v!q_v!}{(p_v+q_v+n_v+1)!}.
$$
略去只依赖游走的正常数，这一项就是第 $v$ 点换为 $4+2n_v$ 维均匀球面后，仍然只用原来两个复坐标所得的模方。给定这两个坐标的各自长度，各自的角系统独立，$x$ 角为无场圆模型，$y$ 角为同向非负场圆模型。因 $j,k$ 在不同格点色上，$x_j x_k$ 的条件均值实且在 $[0,1]$，$y_s$ 的条件均值非负。逐条路得到所需上界，再用非负求和即可。这就证明 (6)，进而由 (5) 得到 (4)。

## 只余混合误差

取 $X_i=X_i^h$。对 $\mathcal B$ 上的实函数 $f$，在 $l$ 的支撑取零，在 $r$ 的支撑取一。记
$$
     U_f=\sum_i f_i X_i-P_r,\qquad
     V_f=\sum_i f_i Y_i-P_r,\qquad
       \mathcal C(f)=\tfrac12\sum_{i\ne j}(f_i-f_j)^2 C_{ij}^h .
$$
则
$$
          \boxed{\qquad 2l^\mathsf T K r
                          =\mathcal C(f)-[U_f,V_f].\qquad}           \tag{7}
$$
由 (3)，$[\sum f_i X_i,\sum f_i Y_i]=2\sum r_i m_i+\mathcal C(f)$。两处与 $P_r$ 的交量各为 $2\sum r_i m_i$，而 $[P_r,P_r]=2\sum r_i m_i-2l^\mathsf T Kr$，相减即得 (7)。

与两次使用相同速度相比，混合内积未必是范数平方。这里仍有一个共同投影。记 $\Pi_y^0$ 为[只保留无场平面](occupancy.md#只用无场平面的全纯测试)的投影，像为 $x$ 的全纯函数乘 $E_y$。则
$$
                        \Pi_y^0 U_f=\Pi_y^0 V_f .
                                                                         \tag{8}
$$
事实上对任意该子空间内的有限次 $x$ 多项式乘 $E_y$，$D_{i,y}$ 消去它，$D_{i,x}$ 把它送回该空间。而 $\Pi_y^0 V_i^h$ 的系数是
$2e(p,q)\mathbb E[T_i\mid p]$，即[次数平均 (2)](occupancy.md#删去一组次数)中 $a=h$ 的条件磁化。它也正是 $2\Pi_y^0(y_i E)$，后者用同一份积分模方即可看出。故在所测子空间中两组散度有相同的投影。

## 在实际柱上

取[棋盘端场](checkerboard.md)的显著样本，端场方向取相同的 $aX+bT$，中段只用 $X$ 场。固定 $(T,Y,U,Z)$ 外的投影，剩余半径为 $\lambda_i$。在四维条件图上应用 (7)，$J_{ij}=\lambda_i\lambda_j J^0_{ij}$，$l,r$ 也乘了相应半径及 $b$。设过渡在中段内，距其外至少两层，$f$ 的斜率至多 $C/n$。则由 (4) 有
$$
       \overline{\mathcal C(f)}
           \le \frac C{n^2}
                \sum_{i\in B}\overline{\lambda_i m_i}
           =o(\Gamma).
$$
横线表示对条件环境平均，$\Gamma=\overline{l^\mathsf T K r}$，末式用[端场下的磁化总量](../infrared/hodge.md#两个不同平面的整体旋转)。实图中 $N\ge5$ 即有该四维子空间。额外地，由 (6) 可在 (4) 的右侧以
$\mathbb E_\mu(T_iT_j-U_i U_j)$ 等替换磁化乘积。每项再乘对应 $\lambda_i\lambda_j$ 后平均，可用原图的协方差支配上界为原图两点的 $T$ 磁化乘积。

因此若固定中心异常，显著样本上必须有
$$
 -\overline{[(1-\Pi_y^0)U_f,(1-\Pi_y^0)V_f]}
     \ge 2\Gamma-o(\Gamma)+\overline{\|\Pi_y^0 U_f\|^2}.
$$
本页未排除这个负内积。一个足够的上界是控制其负部在
$C n^{-2}\sum_{i\in B}\overline{\lambda_i m_i}$ 以内，它比 (4) 中已经控制住的两点磁化乘积要宽松。

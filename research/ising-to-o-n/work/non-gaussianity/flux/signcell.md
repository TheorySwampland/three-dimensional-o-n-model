# 给出各轴绝对值后的整圈三阶预测

**研究推导，待复核。** 零场有限铁磁单位球面图。转动分色以后，把各轴绝对值也作为共同资料，并在这份资料下重定 Appell 分母。对整圈任意有号边界，一至三阶只留若干**开链**。特别两处相近时没有独立的二荷二点项。用的是[两份不同场的符号比较 (3)](../../embedding/association/sandwich.md#两份不同场)。

## 旋转

在 $N=3,4$ 取 $d=N-2,\ e=2$。$A$ 是 $d$ 维子空间，$B=A^\perp$。令
$$
    q(v)=|P_A v|^2-\frac dN|v|^2,\qquad
    q_i=q(s_i),\qquad
    J=\frac1d|P_A s_f|^2-\frac1e|P_B s_f|^2
           =\left(\frac1d+\frac1e\right)q(s_f)
$$
其中 $s_f=\sum_i f_i s_i$。对只读各点 $q_i$ 及独立附加噪声的资料，$J$ 的条件均值与任取 $A,B$ 各一根轴作 $X_f^2-Y_f^2$ 的条件均值相同，由块内旋转即得。

取新坐标，使 $N=3$ 时 $A$ 由 $(1,1,1)/\sqrt3$ 张成，$N=4$ 时 $A$ 由 $(e_1+e_2)/\sqrt2,(e_3+e_4)/\sqrt2$ 张成。分别有
$$
     q(v)=\tfrac23(v_1v_2+v_2v_3+v_3v_1),
                    \qquad q(v)=v_1v_2+v_3v_4 .
$$
记 $u_i^a=|s_i^a|$，$\mathcal A$ 为全图的 $u$ 表。给出 $\mathcal A$ 后，各色符号相互独立，每色是边强 $J_{ij}u_i^a u_j^a$ 的零场 Ising。故
$$
                \mathbb E[J\mid\mathcal A]=0,\qquad
                \mathbb E[q_i\mid\mathcal A]=0 .                      \tag{1}
$$
这里 $J_{ij}$ 表原边强。以下估计也适用于任意有限分量、任意固定的无对角实对称二次型 $q$。

## 每色的两个量

以下固定 $\mathcal A$，以 $E$ 记此时的符号期望。给出内区 $\Lambda$ 以外的全部符号，写 $E_h$ 表内区条件律，$E_+$ 表外部全正时的内区律。各色仍独立。对内点置
$$
     K^a_{ij}=E[s_i^a s_j^a],\qquad
     P_i^a=u_i^a E_+\sigma_i^a,\qquad \sigma_i^a=\operatorname{sgn}s_i^a .
$$
$K$ 在**原全图**上计算，$P$ 可换成较小区域的全正值，甚至逐点选区。后一事实由符号单调性和条件化即得。可忽略 $u_i^a=0$ 的零测事件。

暂略颜色。设 $m_i=E_h s_i$，$F_{ij}=E_h s_i s_j$，$F_{ijk}=E_h s_i s_j s_k$。允许位置重合。则
$$
 \boxed{\begin{aligned}
   |m_i|&\le P_i,\qquad |F_{ij}-K_{ij}|\le 2 P_iP_j,\\
   |F_{ijk}-K_{ij}m_k|&\le
      C\big(P_i K_{jk}+P_j K_{ik}+P_iP_jP_k\big).
 \end{aligned}}                                                     \tag{2}
$$

取 $+$ 与 $h$ 两份独立符号，连同绝对值写成实坐标 $s^+,s$，令 $U=(s^++s)/2,V=(s^+-s)/2$。对任意两份标号表 $S,T$ 有
$$
        0\le E_{\rm pair}[U_S V_T]\le
                      E_{\rm pair}U_S\, E_{\rm pair}V_T ,
$$
下标表表示连乘。这是所引的[双副本不等式](../../embedding/association/sandwich.md#两份不同场)，因为全正场逐点支配实际场的绝对值。重复标号可在给定分歧集后把偶次符号换成一，保留所在集合的指示，单调方向不变。于是 $|m_i|\le P_i$，且
$$
   0\le E_+s_i s_j-F_{ij}
     =2E_{\rm pair}(U_iV_j+V_iU_j)
     \le P_iP_j-m_i m_j\le2P_iP_j .
$$
对实际外符号平均，得 $0\le E_+s_i s_j-K_{ij}\le P_iP_j$，二点式随之成立。又有
$$
   F_{ijk}-(E_+s_i s_j)m_k
      =-2E_{\rm pair}\big[(U_iV_j+V_iU_j)(U_k-V_k)\big].
$$
每一项按 $U,V$ 拆开。单枚至多 $P$，双枚至多 $E_+s_l s_k$，因为 $s^+=U+V$ 的所有乘积展开均有非负期望。再用刚得的二点比较即得 (2)。此处保留了指定一对 $i,j$ 的消项。

## 开链

在标号表 $T=(i_1,\ldots,i_k)$ 上令
$$
     H_T=E_h\left[
       \partial_{t_1}\cdots\partial_{t_k}
       \frac{\exp(\sum_l t_l q_{i_l})}{E\exp(\sum_l t_l q_{i_l})}
                          \bigg|_{t=0}\right] .
$$
每枚标号选择 $q$ 的一项，并携带该项的两枚异色腿。把若干对同色腿相连，每腿至多一次。要求标号图不含圈，特别禁止用两条边连同一对标号。未连接的腿称为端点。则 $1\le k\le3$ 时有
$$
   \boxed{\quad |H_T|\le C_k\sum_{\text{开链覆盖}}
          \ \prod_{\text{边 }(i,j;a)} K^a_{ij}
             \prod_{\text{端点 }(l;b)}P_l^b .\quad}                  \tag{3}
$$
孤立标号算一条带两个端点的链。各腿的颜色只按标号处所选的项来定。

以符号翻转可知一阶式直接由 (2) 得出。二阶时，选择两份相同的色对 $a,b$ 才有分母减项。此时是
$$
             F^a_{ij}F^b_{ij}-K^a_{ij}K^b_{ij}.
$$
代入 (2) 后至少一条边断开。不同色对至多有一色相同，无需减项。

三阶先固定每枚标号所选的色对。记各处所选的单项式为 $Q_i,Q_j,Q_k$。要估计
$$
    E_h Q_iQ_jQ_k - E Q_iQ_jQ_k
              -\sum_{\rm cyc}(E Q_iQ_j)(E_h Q_k).                  \tag{4}
$$
若三个色对互异，循环和为零。对每色出现一次、两次、三次分别用 (2)，三次时可保留 $K_{ij}m_k$ 与余项。只有三对颜色构成三角形时才可能闭圈。此时各色均出现两次，完整的三个 $K$ 的乘积由第二项恰好扣掉。

若仅 $i,j$ 的色对相同，第二项为零，循环和仅有一次。与 $k$ 无公共色时用二阶结果乘两个单端即可。若公共色是 $a$，另两色依次为 $b,c$，(4) 等于
$$
       \big(F^a_{ijk}F^b_{ij}-K^a_{ij}m^a_k K^b_{ij}\big)m^c_k .
$$
按 (2) 指定 $i,j$ 作减项，两条平行边仍已消去。

最后三个色对均为 $a,b$。每色 $d=a,b$ 令 $D^d_{ij}=K^d_{ij}m^d_k$，$B^d_{ij}=K^d_{ij}P^d_k$，用三种标号对为下标，另置 $B^d_0=P_i^d P_j^d P_k^d$。对每个非零下标 $l$，
$$
    |F^d_{ijk}-D^d_l|\le C\sum_{r\ne l} B_r^d,\qquad
    |D_l^d|\le B_l^d .
$$
因此
$$
     \left|F^a_{ijk}F^b_{ijk}-\sum_{l\ne0}D_l^aD_l^b\right|
         \le C\!\!\sum_{r,t:\ r\ne t\ {\rm 或}\ r=t=0} B_r^a B_t^b .
$$
确实若两列最大值在同一非零下标，则先减该项，余下重复下标的乘积用其中一列的最大值替换一个因子。若可选不同的最大下标或两列都在零处取最大，直接用最大值的乘积即可。右侧均为开链，(3) 得证。

本页对符号边界逐份成立。给定整张绝对值表时，原图振幅的无条件 Appell 分母一般会变。故 (3) 不直接估计[原外圈判据](appell.md#所需的估计)的左侧。利用 (1) 可把报告与磁平方差一并转到当前条件律，见[平方和检验](signsum.md)。

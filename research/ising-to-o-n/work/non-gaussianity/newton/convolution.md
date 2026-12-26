# 同一份振幅上，两段普通二点的卷积

**研究推导，待复核。** 先取任意有限零场铁磁 Ising 或 XY 图，各点允许有确定的半径 $r_i\ge0$，单点读数为 $z_i=r_i\sigma_i$ 或 $z_i=r_i e^{\mathrm i\theta_i}$，$G_{ij}=\langle z_i\bar z_j\rangle$。在球面 $O(N)$ 图中给定一个实轴或一组平面以外的全部分量，条件核可直接使用下面的比较。所有定标都留在同一份条件图，振幅可以很不均匀。

## 两种范数

取任意 $f\ge0$，$A=\sqrt f G\sqrt f$，乘窗按对角矩阵解读。给定两点 $a,b$，若 $G_{ab}>0$，记 $d=1+\log(r_a r_b/G_{ab})$。则
$$
 \boxed{\quad
      \sum_x f_x G_{ax}G_{xb}
        \le C G_{ab}\min\{\sqrt d\,\|A\|_{\rm HS},\,
                                        d\,\|A\|_{\rm op}\}.
       \quad}                                                      \tag{1}
$$
$G_{ab}=0$ 时左边也为零。第一项的阶不能普遍改善。取等耦合的 Ising 链，端点为 $a,b$，距离 $n$，$f=1$。置 $c=\tanh J\in(0,1)$，有 $G_{ab}=c^n$，左边为 $(n+1)c^n$，而 $d\asymp n$、$\|A\|_{\rm HS}\asymp\sqrt n$、$\|A\|_{\rm op}\asymp1$。

更精确地，若求和限在
$$
           x\in I_t=\{x:\ 0<t G_{bx}\le G_{ax}<2t G_{bx}\}
             \qquad(t>0),
$$
则
$$
             \sum_{x\in I_t} f_x G_{ax}G_{xb}
                  \le C G_{ab}\|A_{I_t,I_t}\|_{\rm op}.           \tag{2}
$$
这里 $C$ 是绝对常数，完全没有 $d$。故把给定两端的热力学极限与固定有限支撑的卷积一起读时，无需对近零的直接响应取对数。

### 访问概率

对单位半径磁核 $g$，有一份概率上的非负变量 $V_x$ 满足
$$
 \mathbb E V_x=g_{ax}g_{bx}/g_{ab},\qquad
 \mathbb E V_x V_y\le Cg_{xy}
            (g_{ax}g_{by}+g_{ay}g_{bx})/g_{ab},\qquad 0\le V_x\le1 .
                                                                    \tag{3}
$$
这里 $g$ 保留含半径的边强，$G_{ij}=r_i r_j g_{ij}$。Ising 取[有源流加真空流的整分量](../../ising-i/transfer.md#四点证明)是否经过 $x$，双访用该处引用的删簇比较。XY 可以直接取[双定向的条件访问概率 (4)](../../switch/identity.md#拆点与一次访问)，在 $n^2$ 加权下令 $V_x=b_x/n$，对 $G_{xy}C(a+b-x-y)$ 用该页 (3) 即得。也可在[开迹的双访 (1)](../../switch/background.md#定理)取空背景。两者都适用于相同的端点，或由两个不同的标签放在同一处处理。

以 $U_x=r_x^2 V_x$，$u_x=\mathbb E U_x$，(3) 给
$$
   \mathbb E U_x U_y
           \le C G_{xy}(G_{ax}G_{by}+G_{ay}G_{bx})/G_{ab}
           \le C' G_{xy}\sqrt{u_x u_y}\quad (x,y\in I_t).
$$
故取 $z_x=\sqrt{f_x u_x}$ 于 $I_t$ 得
$$
           \|z\|_2^4\le
              \mathbb E\left(\sum_{x\in I_t} f_x U_x\right)^2
              \le C'\langle z,A_{I_t,I_t}z\rangle .
$$
这证明 (2)。由于 $g_{ab}g_{ax}\le g_{bx}$ 及 $g_{ab}g_{bx}\le g_{ax}$，非零项满足
$$
 (r_a/r_b)g_{ab}\le G_{ax}/G_{bx}\le(r_a/r_b)/g_{ab}.
$$
两式由置换端点再用 (3) 的 $V\le1$ 得到，零相关情形直接按连通分量处理。只须 $O(d)$ 个不交的比值档。各主子矩阵的算子范数至多为全阵的相应范数，另一方面它们的平方和至多为全阵 Hilbert–Schmidt 范数的平方。分别直接相加及作 Cauchy 即得 (1)。

## 用一个磁窗消掉算子范数

取 $F\ge0$，$m=GF$，$L=G(F,F)>0$。令
$$
        H_{ij}=\sum_{x:m_x>0}
                      \frac{F_x G_{ix}G_{xj}}{m_x}.
$$
则
$$
          L^{-1}mm^{\mathsf T}\preceq H\preceq G .
$$
第一式是 Cauchy，第二式用 $f_x=F_x/m_x$，$m_x=0$ 时令 $f_x=0$。在 $f$ 的正支撑上，$A$ 有严格正特征向量 $\sqrt f\,m$ 对应特征值一，故 $\|A\|_{\rm op}=1$。于是 $G^{1/2} f G^{1/2}$ 也是收缩。这里的矩阵次序本身不给出逐项上界。

现在给定任意正数 $a_i$。在每个 $x$ 上按 $G_{ix}/a_i$ 的二进档将 $i$ 分组，忽略比值零的项。只在同组的 $i,j$ 间保留上式的加项，所得矩阵为 $H^\circ$。将 (2) 的比值档放宽一倍，取 $t=a_i/(2a_j)$，得到
$$
                     0\le H^\circ_{ij}\le C G_{ij}.                 \tag{4}
$$
(4) 只需两档，与分组总数无关。还可以逐点 $x$ 删除任意多的整组。对 $P_i\ge0$，令
$$
 z_{x,k}=\sum_{i\text{ 在保留组 }k}P_i G_{ix},\qquad
 Z_x=\sum_k z_{x,k},\qquad
 n_x=Z_x^2\Big/\sum_k z_{x,k}^2 ,
$$
零分母取 $n_x=0$。逐点再跨点作 Cauchy 有
$$
            \left(\sum_x F_x Z_x\right)^2
                 \le\left(\sum_x F_x m_x n_x\right)H^\circ(P,P).
                                                                    \tag{5}
$$
不删组时左边正是 $G(P,F)^2$。这里 $n_x$ 按实际质量计，若每个 $x$ 的最大组都保留固定比例，只须付 $L$ 的固定倍数。

## 对两份角度比较的用途

取两个互不相交的块。第一块为实轴或平面，其磁核记为 $G$，第二块为平面，核记为 $J$。两个块在所给振幅下独立，仍按上述实符号或圆周读数的单位。令 $F,W,\lambda\ge0$，
$$
       v_i=J(i,W),\quad d_{ij}=\tfrac12\langle z_i z_j\bar z_W^2\rangle_{\rm 第二块},
       \qquad P_i=\lambda_i v_i .
$$
不删组。取任意点对分割 $\mathcal E$，记 $\Sigma_E$ 为在 $E$ 上按 $\lambda_i\lambda_j$ 求和。由[逐项双角比较](../arrival/apart.md#有限图上保留位置对)有
$v_i v_j\le\sqrt{2d_{ij}J_{ij}J(W,W)}+2d_{ij}$。代入 (5)，用 (4) 仅在 $d_{ij}$ 那一份，再逐组作 Cauchy 得
$$
 \frac{G(P,F)^2}{\sum_x F_x m_x n_x}
     \le C\sum_{E\in\mathcal E}
       \left\{
       \sqrt{J(W,W)(\Sigma_E G_{ij}d_{ij})(\Sigma_E H^\circ_{ij}J_{ij})}
                         +\Sigma_E G_{ij}d_{ij}
       \right\}.                                                   \tag{6}
$$
分母为零时左边按零读。第一份保留的是外窗的一条真实桥在两处访问。第二份把[原比较](../arrival/apart.md#有限图上保留位置对)中的 $G_{ij}$ 换成了 (4) 的核，仍有内窗信息。此式逐张振幅表成立，允许分组参数依赖两张表。要从这里放宽二荷纪录指数二，还缺少 $n_x$ 的有效控制，以及第二份在小距离上好于 (4) 的定量估计。不能把 $H\preceq G$ 直接代替 (4) 作任意点对的比较。

# 同平面标记和跨平面标记之间的正输运

**研究推导，待复核。** 取有限零场球面铁磁图。$X,Y,Z$ 为三根实轴，**不带** $\sqrt2$。先给出一个适用于所有固定有限 $N\ge3$ 的输运式。四分量时两边都有同平面版本，还能和[两输入的和报告](../reconnect/twin.md)中的两种响应作直接比较。

## 一次旋转给两张表

取非负磁窗 $f$，定义 $F_X=X_f^2$，其它实轴同理。给出全部格点的 $r_i=X_i^2+Y_i^2$，写帽号为给定 $r$ 的条件均值。置
$$
   a_i=\widehat{X_iY_i X_fY_f},\qquad
   m_i=\widehat{X_iZ_i X_fZ_f},\qquad
   C_{ij}=2\widehat{X_i X_f Y_i Y_j}\,\widehat{Z_j Z_f},\qquad
   L_{ij}=2\widehat{X_i X_f Y_j Y_f}\,\widehat{Z_i Z_j}.
$$
所有这些量非负。给定 $r$ 后两块角图独立，每块的实色矩按边重数展开有非负各项。$L$ 对称，因为 $X,Y$ 可以交换。

对任一连续可微的实测试 $\psi(r)$，有
$$
     \boxed{\qquad
          \mathbb E[(a_i-m_i)\psi]
                =\mathbb E\sum_j C_{ij}\partial_j\psi
                =\mathbb E\sum_j L_{ij}\partial_j\psi .
           \qquad}                                                  \tag{1}
$$
确实，对共同旋转 $\mathcal RY=Z,\ \mathcal RZ=-Y$，有 $\mathcal R r_j=2Y_j Z_j$。分别给 $X_iX_fY_i Z_f\,\psi$ 和 $X_iX_fZ_iY_f\,\psi$ 作旋转分部，前四腿求导后取条件平均均为 $m_i-a_i$，而 $\psi$ 的导数项给出所列两张表。这里不把任一张表认作另一张表的逐点值。

特别对递增测试，按 $a_i$ 取权占优于按 $m_i$ 取权。两者质量相同。连续可微测试足以比较所有递增事件，例如对连续递增函数先截在闭立方体再正卷积，紧集的上闭包则可用到该集的负部距离逼近。对 $N=4$ 再取第四轴 $W$，记
$$
                 b_i=\widehat{Z_iW_i Z_fW_f}.
$$
以 $1-r$ 为振幅交换两块重作 (1)，有
$$
              \mathbb E[(m_i-b_i)\psi]
                          =\mathbb E\sum_j L^B_{ij}\partial_j\psi ,
       \qquad L^B_{ij}=2\widehat{Z_i Z_f W_j W_f}\,\widehat{X_i X_j},
                                                                    \tag{2}
$$
也可用对应的 $C^B$。因此在原振幅偏序下，三份正测度的次序为 $a_i\succeq m_i\succeq b_i$。两端的密度分别逐坐标不减和不增，由圆周 Ginibre 即得，见[起点的两荷密度](../symmetric/initial.md#起点的另一组正密度)。

如令 $\langle X_f^2\rangle=1$，以 $T_i$ 表对应的一条普通概率桥的实际时间，在四分量上还有
$$
 \begin{gathered}
       \mathbb E a_i=\mathbb E m_i=\mathbb E b_i
                                       =\tfrac12\mathbb E T_i,\\
       \mathbb E L_{ij}=\mathbb E C_{ij}
       =\mathbb E L^B_{ij}=\mathbb E C^B_{ij}
                                       =\tfrac14\mathbb E(T_iT_j).
                                                                    \tag{3}
 \end{gathered}
$$
第一行见[一次切口](../symmetric/initial.md#起点的另一组正密度)。第二行取 $\psi=r_j$，由 (1)、(2) 及整组对换有 $\operatorname{Cov}(m_i,r_j)=0$。也可直接在 $a_i$ 偏置下把整条桥归还给第一块，给定桥以后 $r_j$ 的均值为 $T_j+(1-T_j)/2$。这一步用[共同底层测度](../traceaxis/color.md#一份公共的底层测度)，允许 $i=j$。

## 给出逐点和后的角度

以下固定 $N=4$。令
$$
       p_i=X_i^2-Z_i^2,\qquad q_i=Y_i^2-W_i^2,\qquad
       u_i=X_i^2+Z_i^2,\qquad p_i+q_i=2r_i-1 .
$$
给出 $u$ 后，零场先验的 $p,q$ 来自两份相互独立的半径图。另给出逐点和的任意高斯报告 $\mathcal O$，用已读记录写似然
$$
              \exp\left\{\sum_i h_i r_i-\tfrac12\sum_i d_i r_i^2\right\},
                     \qquad d_i\ge0.
$$
这也允许[逐步选精度](../symmetric/adaptive.md#振幅和旋转)。固定 $u,\mathcal O$ 以后，$(p,-q)$ 在这个偏序下有格条件。因为两份原角图的第一轴平方振幅各有格条件，整组坐标同时反向不影响此性质。新增对数权在 $p_i,-q_i$ 的混合二阶导数为 $d_i/4\ge0$，其余交叉导数为零。

写 $\mathbb E_o,\operatorname{Cov}_o$ 是只给 $\mathcal O$ 的条件运算。用 $A=F_X,\ B=-F_Z$，令
$$
       v_i^D=\operatorname{Cov}_o(D,r_i),\qquad
           \ell_i^A=\mathbb E_o a_i,\qquad
           \ell_i^B=\mathbb E_o b_i,\qquad D=A,B .
$$
这四项均非负。对 $v$ 用 $r$ 的格条件及给定 $r$ 后的两块各自单调性。精确有
$$
   \boxed{\begin{aligned}
          v_i^D-\ell_i^D&=\operatorname{Cov}_o(D,q_i)\\
          &=\operatorname{Cov}_o\!\left(
                  \mathbb E[D\mid u,\mathcal O],
                  \mathbb E[q_i\mid u,\mathcal O]\right)-R_i^D,\\
        R_i^D&=-\mathbb E_o\operatorname{Cov}(D,q_i\mid u,\mathcal O)
                         \ge0 .
   \end{aligned}}                                                     \tag{4}
$$
先说明第一行。由
$$
        q_i=r_i-\tfrac12-\tfrac12\big[(X_i^2-Y_i^2)
                                            -(Z_i^2-W_i^2)\big]
$$
和给定 $r$ 后的整组旋转，$\widehat{F_X(X_i^2-Y_i^2)}=2a_i$，对 $F_Z$ 同理。异块项为零，即得首行。末行用给定 $u$ 后 $A,B$ 的条件符号平均在 $p$ 上都不减，与 $-q_i$ 同向。给出报告在已给 $p,q,u$ 后不再影响符号。中间是总协方差公式。

与独立输入的[差梯度](../reconnect/twin.md#先验与试验)相比，(4) 多出一个明确的条件均值项。原图没有报告时它恰为零，因为给定 $u$ 有 $\mathbb E[q_i\mid u]=0$，而 $R_i^D$ 也为零。给出报告后，不能只用 $u$ 下的格条件删去它。

## 报告的空间导数

在固定报告参数 $h,d$ 下，无需对这些参数作随机分部。由 (1) 对似然本身作测试，
$$
 \begin{aligned}
    \ell_i^A-\mathbb E_o m_i
          &=\sum_j\mathbb E_o[L_{ij}(h_j-d_j r_j)],\\
    \mathbb E_o m_i-\ell_i^B
          &=\sum_j\mathbb E_o[L^B_{ij}(h_j-d_j r_j)] .
 \end{aligned}                                                       \tag{5}
$$
另有下式，用 $K_{ij}=\widehat{Y_iY_j}\,\widehat{W_iW_j}$，
$$
          v_i^D-\ell_i^D
             =2\sum_j\operatorname{Cov}_o\!\left(
                              D, Y_iW_iY_jW_j(h_j-d_jr_j)\right)\ .                  \tag{6}
$$
确实对 $Y,W$ 的共同旋转使用 $Y_i W_i$ 及 $DY_i W_i$ 分部，因 $D$ 不动。写 $\widehat{\operatorname{Cov}}$ 为给定 $r$ 后的协方差。引入两张非负表
$$
  \begin{aligned}
    P^A_{ij}
       &=\tfrac12\widehat{\operatorname{Cov}}(F_X+F_Y,X_iX_j+Y_iY_j)
                                              \,\widehat{W_iW_j},\\
    P^B_{ij}
       &=\tfrac12\widehat{\operatorname{Cov}}(F_Z+F_W,Z_iZ_j+W_iW_j)
                                              \,\widehat{Y_iY_j}.
  \end{aligned}
$$
由[两份角的配对 (2)](../cascade/pairing.md#四端的不同配对)，
$$
                0\le P^A_{ij}\le L_{ij},\qquad
                0\le P^B_{ij}\le L^B_{ij}.                          \tag{7}
$$
具体以 $z=X+\mathrm iY$ 为例，该文给出的条件实协方差在零与 $\widehat{z_i z_j\bar z_f^2}/2$ 之间。分子展开或圆周旋转给 $\widehat{z_i z_j\bar z_f^2}=8\widehat{X_i Y_j X_f Y_f}$。条件 $r$ 引起的半径已吸入外腿及边强，可用极化或逐项展开处理非负窗。

记 $\sigma_j=h_j-d_jr_j$。则
$$
 \boxed{\begin{aligned}
      v_i^A&=\mathbb E_o m_i+\sum_j\mathbb E_o P^A_{ij}\sigma_j
                    +2\sum_j\operatorname{Cov}_o(\widehat A,K_{ij}\sigma_j),\\
      v_i^B&=\mathbb E_o m_i-\sum_j\mathbb E_o P^B_{ij}\sigma_j
                    +2\sum_j\operatorname{Cov}_o(\widehat B,K_{ij}\sigma_j).
 \end{aligned}}                                                     \tag{8}
$$
事实上按整组角旋转分开实点积部分与二荷部分，
$$
        2\widehat{\operatorname{Cov}}(F_X,Y_i Y_j)\widehat{W_i W_j}
                                         =P^A_{ij}-L_{ij}.
$$
将这一项代入 (6) 的全协方差公式，恰与 (5) 的 $L$ 抵消。对 $B=-F_Z$ 略去负号后同样计算即可。这里 $\mathbb E_o P^A_{ij}\sigma_j$ 表示两者乘积的后验均值，$P^B$ 同。

## 磁极点上径向表的正总量趋零

取三维最近邻、[周期磁化率端点](../../continuity/endpoint.md)、四分量、W 与可积二荷纪录，在[正秩一增边](../arrival/polemode.md#固定增边参数)后逼近磁极点。此处 $f$ 是该页 $F$，$w$ 是该页 $H$，$M=(X_f,Y_f,Z_f,W_f)$。无报告时有
$$
       \boxed{\qquad
            \mathbb E\sum_{ij}w_i w_j(P^A_{ij}+P^B_{ij})\to0 ,
                  \qquad
            \mathbb E\sum_{ij}w_i w_j L_{ij}\to 2 .
               \qquad}                                               \tag{9}
$$
第二式的常数按下段计算。首式中还可在给出任意报告后将表换为条件均值，再乘任意有界的报告选权。这只需非负性和去条件。

确实由无迹平方逼近和两块条件独立，
$$
     \mathbb E\widehat{\operatorname{Var}}(F_X+F_Y)
       +\mathbb E\widehat{\operatorname{Var}}(F_Z+F_W)\to0 .
$$
这是因为两项之差的目标 $\sum_i w_i(2r_i-1)$ 已知。另一方面
$$
    \sum_{ij} w_i w_j P^A_{ij}
         =\tfrac12\widehat{\operatorname{Cov}}\!\left(
              F_X+F_Y,\,
              \left(\sum_i w_i X_i W_i\right)^2
                       +\left(\sum_i w_i Y_i W_i\right)^2
                                                   \right) .
$$
两枚内和在固定高矩下逼近 $X_fW_f$ 及 $Y_fW_f$，故对条件协方差用 Cauchy 即得首式。又
$$
      \mathbb E\sum_{ij} w_i w_j L_{ij}
           =2\mathbb E X_f Y_f
                  \left(\sum_i w_i X_i Z_i\right)
                  \left(\sum_j w_j Y_j Z_j\right)
                              \to 2\mathbb E G_1^2G_2^2G_3^2=2
$$
其中 $G_1,G_2,G_3$ 为独立标准正态。这与 (3) 及一条桥的 $\chi_2^2$ 时长相合。

(9) 只能去掉绝对值被常数倍 $w_j$ 控制的 $\sigma_j$ 在 (8) 里产生的径向项。对小剂量高斯报告，单个 $\sigma_j$ 的典型大小仍可能远大于 $w_j$，另有 (8) 中的协方差项。因此 (9) 尚未把两种响应直接等同。

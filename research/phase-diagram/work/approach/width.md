# 用实际场路的平均步数测试正场相界宽度

研究推导，待复核。有限偶周期，$N=3,4$，各向同性 $\kappa$ 上把活动平面 $X,Y$ 的键改成 $\gamma=\kappa+q$，$q\ge0$，实场 $hZ$，$0<h\le1$。普通键在固定正紧区间。记
$$
 \begin{gathered}
   K_q(x)=E_q X_0 X_x,\quad \chi_q=\sum_x K_q(x),\quad
         M_q=E_q Z_0,\qquad m=M_0,\quad S=m/h=\chi_0,\\
   b=E_0[Z_0 Z_{e_1}-X_0 X_{e_1}],\qquad
   L_*=\frac{6\kappa b}{hm},\qquad
   \chi_2(q)=\sum_x E_q[X_0X_xY_0Y_x].
 \end{gathered}
$$
下标零仍保留场。用 $\mathbf P_q$ 表插入两枚活动 $X$ 标签、一枚置零另一枚对全图求和的归一路律，$D$ 是其步数，$r=\log(\gamma/\kappa)$。各向同性时 $\mathbf E_0 D=L_*$，且 $c S^{9/14}\le L_*\le C S$，见[全温区步数](../disorder/duration.md#从磁化率下降到平均步数)。

## 一阶衰减的上界

有
$$
 \boxed{\begin{aligned}
     \chi_q\mathbf E_q e^{-rD}&=M_q/h\le S,\\
     \chi_q\mathbf E_q[D e^{-rD}]&\le
           \begin{cases}
            S L_*, &N=4,\\
            S L_*+C q h^{-2}\chi_2(q), &N=3 .
           \end{cases}
 \end{aligned}}                                                    \tag{1}
$$
这是实际改变了图后的估计。特别在四分量，场路的步数总密度在活动增键时仍受各向同性量控制。

第一行由[场端换色](tilt.md#换回未削弱的活动路)和径向 FKG。令 $\Pi_{ij}$ 为两端固定的 $X$ 路权，质量 $K_q(i-j)$。则
$$
          B_q=E_q[Z_0 Z_{e_1}]-\Pi_{0,e_1}[e^{-rD}]
$$
正好只计两枚 $Z$ 腿各自通场的权，因为两腿互接时可改为 $X$ 色。切割一条场路的一步，和各向同性图同样得到
$$
                  h^2\chi_q\mathbf E_q[D e^{-rD}]
                                     =6\kappa B_q.                 \tag{2}
$$
具体地，按体积计，真实场路总步数期望是 $h^2\chi_q\mathbf E_q[D e^{-rD}]/2$，而每条无向边的场路副本数期望为 $\kappa B_q$。

四分量时 $B_q=E_q(Z_0 Z_{e_1}-W_0 W_{e_1})$，$W$ 为另一被动轴。给定两块半径表，被动角的和角余弦乘振幅均值随被动平方表不减。增加 $q$ 只提高活动平方表，由条件圆周 Ginibre 与 FKG。因此 $B_q\le B_0=b$。三分量时同样有 $E_q Z_0 Z_{e_1}\le E_0 Z_0 Z_{e_1}$，又 $K_q(e_1)\ge K_0(e_1)$，故
$$
                B_q\le b+r\,\Pi_{0,e_1}D
                               \le b+C q\chi_2(q).
$$
末步在所指定路任一步切开，两段用 $X,Y$ 色，在每一割口两端和原两端用[实标签移动](triangle.md#沿路长度的二阶矩)，给出所写二荷和。推导 (1) 只用到两根活动空轴，不用三空轴的 (5)。

## 若相界比平均步数倒数还窄

设 $Q_L$ 是 $\chi_q$ 首次达到 $2S$ 的 $q>0$，只在给定的键区间内首次到达时讨论。连续性和 $\chi_q$ 单调由有限图与半径比较保证。若
$$
                              \epsilon=Q_L L_*\to0 ,
$$
则在四分量，实际活动路在某个 $0<q\le Q_L$ 必有
$$
       \boxed{\qquad
        \mathbf E_q D\asymp L_*,
            \quad
        \mathbf E_q D^2/(\mathbf E_q D)^2\ \ge c/\epsilon .
                \qquad}                                           \tag{3}
$$
在三分量，若沿 $0\le q\le Q_L$ 有
$$
                        Q_L \chi_2(q)\le C_0 b                     \tag{4}
$$
则仍有 (3)，常数可依赖 $C_0$。不作 (4) 时可取一个两难结论，要么出现这样的长尾，要么某处 $\chi_2(q)>b/Q_L$。

确实在 $Q_L$，由 (1) 首行有 $r\,\mathbf E D\ge1/2$。因 $r\le C Q_L$，对任意固定大数 $A$，当 $\epsilon$ 充分小时，在某个中间 $q$ 有 $\mathbf E_q D=A L_*$。取 $A$ 为 (1) 第二行上界除以 $S L_*$ 后统一上界的两倍以上，则
$$
          \mathbf E_q[D(1-e^{-rD})]\ge\tfrac12 A L_* .
$$
用 $1-e^{-rD}\le rD$ 得 (3)。也可取固定小 $c_0>0$ 得到更直接的必要条件
$$
           \mathbf E_q[D\mathbf1_{\{D\ge c_0/Q_L\}}]
                                  \ge c_1\mathbf E_q D .
$$
所以只需这一份步数按均值归一后有一致可积性便能排除相应情形，无须完整二阶矩。这里的中间参数还可限制在 $\chi_q\le2S$ 与 $\mathbf E_q D=A L_*$ 的第一次到达处。

在无限体积，若[活动有序边界](gate.md)满足 $Q_h(\kappa)L_*(\kappa,h)\to0$，其中 $L_*$ 用各向同性正场体极限，则对每个固定 $h$ 先取实际有序点逼近上界，其 $\chi_q$ 沿全部充分大周期必超过 $2S$，由[真实活动场割线](../stream/torque.md#保留被动场和撤去被动场)。因而也产生以上有限周期的必要条件。三分量 (4) 可例如由 $\chi_2(q)\le C b L_*$ 保证。四分量无需这项。这里尚未证出所需的一致可积性。[两根最强空轴的三路比较](pair.md)中整盒误差不能忽略。若取四分量有序紧区间，已由[精确斜率](slope.md)得到 $Q_h L_*\to\beta$（$\kappa\to\beta$ 有序），不涉及此问题。

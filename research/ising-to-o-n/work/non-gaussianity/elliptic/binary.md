# 逐点二元读数的可预测系数

**研究推导，待复核。** 用[真实横色](space.md)上的固定有限图，$f>0$。以下可以完全不用高斯报告或连续精度。固定有限次试验。每次依据已读二元字选择一个点 $i=i_a$，在该处读一个二元数 $\sigma_a$，给定真实 $Y$ 和过去字后有
$$
        \Pr(\sigma_a=+\mid Y,\text{过去})=p_a(Y_i).
$$
要求 $p_a,1-p_a$ 在 $[-\sqrt2,\sqrt2]$ 上光滑严格正且对数凹，$p_a'>0$。记实际读数对应的似然因子为 $P_a=p_a$ 或 $1-p_a$，定义
$$
              k_a=(\log P_a)',\qquad W_a=-(\log P_a)''\ge0 .
$$
函数的自变量均是 $Y_i$。点可重复，$p_a$ 也可根据已经看到的字决定。

## 直接递推

把 $h$ 初始化为 $f$，$L=r^\top h$，尖括号表示当前二元字后、下一位以前的条件平均。令
$$
       b_a=\frac{\langle(L-V_0)p_a(Y_i)\rangle}
                    {\langle r_i p_a'(Y_i)\rangle},\qquad
          h_i\ \longleftarrow\ h_i-b_a k_a(Y_i) .
                                                                    \tag{1}
$$
更新用到 $P_a$ 的种类，$b_a$ 本身在读这一位以前就完全确定。每次更新后 $\langle L\rangle=V_0$。确实在正结果的未归一积分中，更新的期望恰是 $-b_a\langle r_i p_a'\rangle$，负结果有相反号，故归一后都得到原均值。

给定任意 $\epsilon>0$，在各最终字上存在关于真实 $Y$ 的光滑梯度场 $c$，使
$$
    \boxed{\quad
        \mathbb E\left[
         \mathcal E(c)+\sum_{ij}Q_{ij}(\partial_j c_i)^2
            +\sum_a W_a I_{i_a}(c_{i_a}-b_a)^2\right]
                       \le\delta+\epsilon .
       \quad}                                                       \tag{2}
$$
同时有[真实横色的测试 (2)](layer.md#同时控制)。特别对任意有限树，
$$
            \mathbb E\sum_a W_a I_{i_a}
                    (b_a-\bar b_{i_a})^2\le\delta,\qquad
   \bar b_i=\frac{\sum_{a:i_a=i} W_a b_a}{\sum_{a:i_a=i} W_a} ,
                                                                    \tag{3}
$$
零分母取零，$I_i=Q_{ii}$。如果一次一位直到所有位置都激活，(3) 仍然在同一份原图亏损内。

**证明。** 给定各自旋和以往字，
$\mathbb E_{\rm new} k_a=0$，$\mathbb E_{\rm new} k_a^2=\mathbb E_{\rm new} W_a$，由两份似然之和为一。这使 $h^\top Qh$ 每步的条件平均增加恰好 $\mathbb E_{\rm new} W_a I_i b_a^2$，$h$ 的均值不变。

给定全部字后使用[最后一层的旋转 (4)](layer.md#最后一层的旋转)，其中
$$
       L_i^{\rm score}=-\sum_{a:i_a=i} k_a,\quad
       T_i=\sum_{a:i_a=i} W_a,\quad
       d_i=\partial_i h_i=\sum_{a:i_a=i} b_a W_a.
$$
$T_i,d_i$ 现在都是 $Y_i$ 的函数。该式的混合导数只需对似然的对数取二阶导数、对 $h_i$ 取一阶导数，因此原计算不变。再把 $h^\top Qh$ 的各步更新合入，完成平方即给 (2)，因为末字处 $\langle L\rangle$ 恒为 $V_0$。固定图上全部字有限，每份似然光滑严格正，值域稠密性的应用同前。去掉各位置最后的平方均值即可先得 (3) 加 $\epsilon$，再令 $\epsilon\downarrow0$。

## 只读一个线性位

以下固定 $0<\lambda<1/\sqrt2$，每个被选位置恰读一次
$p(y)=(1+\lambda y)/2$。访问次序可以依先前读数决定。记 $b_i$ 为点 $i$ 所用系数，它在读该点之前已知，
$$
                     b_i=\frac{\langle(L-V_0)Y_i\rangle}
                                   {\langle r_i\rangle}.
$$
若图的度数和边强有固定上界，$A$ 是最终所读的点集，则
$$
 \boxed{\quad
   \mathbb E\left[\sum_{i\in A} f_i r_i b_i^2+
       \sum_{i<j\,:\,i,j\in A} K_{ij}Q_{ij}(b_i-b_j)^2\right]
                  \le C_{\lambda,N,J}\,\delta .
        \quad}                                                       \tag{4}
$$
这只用给定二元字的物理矩和递推 (1)，不需要求椭圆方程。常数允许依赖上述度数上界。

说明端点振幅的处理。令 $q_i=1-Y_i^2/2$。给定 $Y$ 的 $X,Z$ 图上，插入两色时每处实际腿仍带半径。由[移动实标签 (2)](../twoplane/current.md#移动单个实标签)的符号证明，在实际坐标上
$$
               K_{ij}Q_{ij}\lesssim I_i/q_i,\qquad
                      f_i r_i\lesssim I_i/q_i .
                                                                    \tag{5}
$$
的确，将 $Z_j$ 移往 $Z_i$ 后符号相关至少增加一份原相关乘
$\tanh(K_{ij}|Z_i Z_j|)\gtrsim K_{ij}|Z_i Z_j|$ 的下界，改换振幅后多出 $Z_i^2$，其平均插入比至少为 $c q_i$。这个比用条件奇偶给出局部度数矩一致有界，再用条件角图的球面积分。第二式在 $P=Z_f$ 中只保留 $f_i Z_i$，同样多出 $Z_i^2$。

在任一完整字上，固定其它位置的 $Y$，以 $I_i$ 加权后 $Y_i$ 的未归一密度为
$$
      P_i(Y_i)\sum_{d\ge4} a_d q_i^{(N-3)/2+d/2},\qquad a_d\ge0,
$$
$P_i$ 为实际结果似然，未读时取一。给出字以后，适应次序不再引入其它因子。确实先验给 $(N-3)/2$，余下的角配分乘 $I_i$ 直接按实色边展开，$d$ 是计入四根标签的该点总度。各色次数偶且 $X,Z$ 各至少一次，故 $d\ge4$。

对每个 $\eta\ge2$、$q=1-y^2/2$ 有
$$
  \eta\int_{-\sqrt2}^{\sqrt2} y^2 q^{\eta-1}u^2\,dy
                 =\int_{-\sqrt2}^{\sqrt2} q^\eta(u^2+2 y u u')\,dy.
$$
由 $1=q+y^2/2$ 和 Cauchy，$\int q^{\eta-1}u^2\lesssim\int q^\eta(u^2+(u')^2)$。$P_i$ 有固定正上下界，逐项应用到 $u=c_i-b_i$，$b_i$ 给定字后为常数。由于 $W_i=\lambda^2/(1+\sigma_i\lambda Y_i)^2$ 有固定正下界，(2) 给
$$
             \mathbb E\sum_{i\in A} I_i(c_i-b_i)^2/q_i
                                \lesssim \delta+\epsilon .
$$
和 (5) 一同代入 $\mathcal E(c)$ 的比较，令 $\epsilon\downarrow0$ 即得 (4)。

## 在同一点连续读两次

改按每个访问点连续读两个独立线性位，先把各点都安排一次这样的双读。次序可适应。下式所有局部均值均在该点**第一位以前**取。置
$$
 \begin{gathered}
       R_i=\langle r_i\rangle,\quad J_i=\langle I_i\rangle,\qquad
       U_i=\langle r_i Y_i\rangle,\qquad
       b_i=\langle(L-V_0)Y_i\rangle/R_i ,\\
       A_i=\langle(L-V_0)Y_i^2\rangle,\qquad
       D_i=A_i-2b_i U_i .
 \end{gathered}
$$
第一位为 $\sigma=\pm1$ 后，(1) 直接给出第二位的系数
$$
                      b_i'=b_i+
                         \frac{\sigma\lambda D_i}{R_i+\sigma\lambda U_i}.
$$
两位的 $W$ 均有固定正下界，分母至多 $(1+\lambda\sqrt2)R_i$。代入 (3)，得
$$
                \boxed{\quad
             \mathbb E\sum_i J_i\,D_i^2/R_i^2
                                      \le C_\lambda\delta .
                 \quad}                                               \tag{6}
$$
给定真实 $Y$，$L$ 关于各次读位的鞅性来自 (1) 的更新项均值为零。到第 $i$ 点开始读的时刻有界，故
$\mathbb E A_i=\operatorname{Cov}(M^2,Y_i^2)=-2\mathbb E I_i/N$。于是对任意确定权 $w_i$ 有
$$
 \left|\sum_i w_i(\mathbb E I_i/N+\mathbb E[b_i U_i])\right|^2
                \le C_\lambda\delta\sum_i w_i^2\mathbb E[R_i^2/J_i].
                                                                    \tag{7}
$$
这里仍要估计读到该点以前，由预测 $b_i$ 和带根的横色均值 $U_i$ 产生的项。若同一处不连续读而在若干位后再读，(3) 同样控制两次系数之差。

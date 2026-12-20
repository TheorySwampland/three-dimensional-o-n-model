# 条件符号的角导数与两个互伴随算子

沿用[条件符号](split.md)和[局部折叠](fold.md)的设定。取非参考 XY 极端态 $\eta$，令
$$
 r_i=\cos\alpha_i,\quad u_i=\sin\alpha_i,\quad 0<\alpha_i<\pi/2 .
$$
$f$ 的角导数 $\partial_i f$ 指只改 $\alpha_i$，同时按对应的边强变化对两色实际条件核 $K_X,K_Y$ 和正边界核 $P_X,P_Y$ 做有限重加权。其它点振幅以及删去接触 $i$ 的边以后的各核保持不变。这正是[条件核的单点版本](split.md#一个零值必须传播)。对各点取
$$
 \begin{aligned}
  M_i=P_X\sigma_i,\quad &N_i=P_Y\tau_i,\quad
  m_i=K_X\sigma_i,\quad n_i=K_Y\tau_i,\\
  z_i=m_i/M_i,\quad &w_i=n_i/N_i,\quad v_i=M_iN_i,\\
  a_{ij}&=\beta u_iN_i r_jM_j\qquad(j\sim i).
 \end{aligned}
$$
几乎处处 $0<|z_i|,|w_i|<1$。对 $s=0,+$，以下用 $K_c^s$ 分别表示实际和正边界核，定义
$$
 \begin{aligned}
   V_i^{X,s}&=-\beta u_i\sum_{j\sim i}r_j K_X^s(\sigma_i\sigma_j),\\
   V_i^{Y,s}&= \beta r_i\sum_{j\sim i}u_j K_Y^s(\tau_i\tau_j),\\
   D_i^X&=V_i^{X,0}-V_i^{X,+}\ge0,\qquad
   D_i^Y=V_i^{Y,+}-V_i^{Y,0}\ge0.
 \end{aligned}
$$
非负性用相同的[边界二点比较](../../ising-ii/prism/quadrant.md#同一盒两种符号)。

## 角与位置一起变化

对一族函数 $F=(F_i)$ 取
$$
 \begin{aligned}
 (L_X F)_i&=v_i\partial_i F_i
                        +\sum_{j\sim i}a_{ij}(F_j-F_i),\\
 (L_Y F)_i&=-v_i\partial_i F_i
                        +\sum_{j\sim i}a_{ji}(F_j-F_i),\\
 A_X&=L_X+v D^X,\qquad A_Y=L_Y+v D^Y ,
 \end{aligned}
$$
其中末行的第二项为逐点乘法。则
$$
      \boxed{\quad A_X z=0,\qquad A_Y w=0,\qquad
         \sum_i\eta\big(H_i(A_X F)_i\big)
          =\sum_i\eta\big(F_i(A_Y H)_i\big).\quad}                   \tag{1}
$$
最后的互伴随指所写的测试等式。测试取振幅和实际条件核的有界可测函数族，至少一族有固定有限的格点支撑。对每个有关的 $i$，要求固定删点数据后 $F_i,H_i$ 在开角区间局部绝对连续且 $v_i\partial_i F_i,v_i\partial_i H_i$ 有界。这包括 $z,w$ 和下文的有限截断，不作无界算子自伴性断言。

由删边后再加边的有限公式，$\partial_i m_i$ 等于本色分子微分减去 $m_i$ 乘对数分母导数。分子中两个 $\sigma_i$ 消去，故
$$
         \partial_i m_i+V_i^{X,0}m_i
                   =-\beta u_i\sum_{j\sim i} r_j m_j .
$$
$M$ 同理用 $V_i^{X,+}$，第二色交换 $r,u$ 并改变右侧符号。相除得 (1) 的前两项，因而 $v_i\partial_i z_i,v_i\partial_i w_i$ 有界。

固定删点数据，$\alpha_i$ 的条件密度相对于均匀角的对数导数是 $V_i^{X,0}+V_i^{Y,0}$。上面的正边界导数式给
$$
 (\partial_i+V_i^{X,0}+V_i^{Y,0})v_i
       =\sum_{j\sim i}(a_{ji}-a_{ij})
                   +v_i(D_i^X-D_i^Y).                               \tag{2}
$$
在闭区间的两端 $v_i=0$，因为分别有一色不与邻点相接。开区间内它处处正，正边界单点磁化非零不因严格正的有限边强改变而消失，例如可按[单边有理式](recurrence.md#从带振幅的读数到邻点)逐边比较。因此 (2) 作单点分部积分无边界项。再对换一项格点求和的两个端点，得 (1) 末式。

## 截断能量与符号改变

令 $\chi$ 为任意实的有限支撑格点函数，用有向邻边求和，则
$$
 \boxed{\quad
 \sum_i\chi_i\,\eta\!\left[\sum_{j\sim i}a_{ij}(z_j-z_i)^2\right]
 =\sum_i\chi_i\,\eta[v_i(D_i^X+D_i^Y)z_i^2]
  +\sum_{i,j\sim i}(\chi_j-\chi_i)\,\eta[a_{ji}z_i^2] .
 \quad}                                                             \tag{3}
$$
对 $w$ 交换 $a_{ij},a_{ji}$。这是由 $A_X(z^2)_i=\sum_j a_{ij}(z_j-z_i)^2-v_iD_i^X z_i^2$ 与 (1) 直接得到的。改用绝对值时有
$$
  2\sum_i\chi_i\,\eta\!\left[
     \sum_{j\sim i}a_{ij}|z_j|\mathbf1_{\{z_i z_j<0\}}\right]
 =\sum_i\chi_i\,\eta[v_i D_i^Y |z_i|]
   +\sum_{i,j\sim i}(\chi_j-\chi_i)\,\eta[a_{ji}|z_i|].              \tag{4}
$$
单变量绝对值仍绝对连续，而 $z_i=0$ 在原律下是零概率，故可直接用导数链式法则。这里第一色改变符号的权由**第二色**的边界差给出体项。反向亦然。

## 有限域上消去势

取固定有限 $W$，用[四个配分](fold.md#有限区域的四个配分)中的符号定义
$$
       A(r)=a_0(r)/a_+(r),\qquad B(r)=b_0(r)/b_+(r).
$$
在 $i\in W$ 时，$\partial_i\log A=D_i^X$，
$\partial_i\log B=-D_i^Y$。微分时可以保持整个 $W$ 的删边核不动，故
$$
            L_X(Az)=0,\qquad L_Y(Bw)=0\quad\text{于 }W .            \tag{5}
$$
给位置函数相乘的 $A,B$ 在各格点用相同的值，包括边界外邻。若给定 $\mathcal G_W$，在 $W$ 的振幅上用双正边界的 $\lambda_{++}^W$ 积分，此时 $L_X,L_Y$ 本身互伴随，测试须在 $W$ 内有支撑，外邻取零。这由 (2) 中用 $V_i^{X,+}+V_i^{Y,+}$ 代替原对数导数即得。

式 (3) 的体项在右侧非负，(4) 也保留另一色的非负势。因而不能仅以[乘积网络常返](logarithm.md)把它们去掉。式 (5) 虽能以有限域的配分因子消去势，互伴随时的振幅律却同时改变，未得到在原振幅律上的无势能量估计。

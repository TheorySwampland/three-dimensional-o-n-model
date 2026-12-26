# 有荷割上分离响应档的个数

**研究推导，待复核。** [真实余图的分档估计](../splice/level.md)中，自配的指数矩可用 Jensen 支付。给定角流表以后，可见坐标以外没有这份正律。以下先用[有向反平均值界](report.md)让响应的高低差转成近三角的矩阵界，再在其中顺次选主元。一枚远离对角的大主元可以支付中间跳过的全部档数。只对每个标号至多出现一次的**未归一多腿矩**取退火上界。

## 结论

取[有荷表逐对缩放](scale.md#结论)的三维零场最近邻球面、任意固定有限 $N\ge3$，在偶周期磁化率端点取指定周期极限。记录权 $\mathcal M$、右半图归一泛函 $\nu$、有向核 $A$、取限次序及转移参数的一致性均同该文。给定 $B>0$ 与 $0<\tau\le1$。预定 $k\ge1$ 对概率窗 $u_i,v_i$ 及 $b_i>0,L_i\ge1$。要求如下。

1. 在每一对支撑中任取 $x_i,y_i$，有 $G_\pi(x_i,y_i)\ge b_i$，并且任取的整表都满足[初图及其镜像的两项条件 (1)](scale.md#结论)，$\delta=\delta(B,\tau)>0$ 充分小。
2. 以下 $2k$ 枚窗在初图的协方差矩阵算子范数至多一，
   $$
           U_i=u_i/\sqrt{b_i L_i},\qquad V_i=v_i/\sqrt{b_i L_i}.
   $$
   此处的矩阵元用 $G_\pi$。

则取 $H=H(B,\tau,t)>0$ 充分大，除去 $\mathcal M$ 质量 $O(e^{-Bk})$ 的例外，不存在非负外窗 $w$、重排后按序编号的窗对、正数 $t_i$ 与集合 $E_i,F_i$ 同时满足下列条件。记 $r_x=A(w,x)$，
$$
 \begin{aligned}
 & t_{i+1}\ge e^H t_i,\qquad u_i(E_i),\,v_i(F_i)\ge\tau,\\
 & r_x\ge e^H L_i^3 t_i\sqrt{b_i}\quad(x\in E_i),\qquad
   r_y\le e^{-H}L_i^{-3}t_i\sqrt{b_i}\quad(y\in F_i),\\
 & \inf_{x\in E_{i+1}}\frac{r_x}{\sqrt{b_{i+1} L_{i+1}}}
      \ \ge\ e^H\sup_{x\in E_i}\frac{r_x}{\sqrt{b_i L_i}}
                              \qquad(1\le i<k).
 \end{aligned}                                                       \tag{1}
$$
允许 $u_i=v_i$。与无荷版本相比，最后一行要求高点所在的响应档也分开。低点不要求有任何下界。$w$、重排、阈值和集合均可在看完记录后选择。把 $r_x$ 换成 $A(x,w)$ 也成立，只须交换角方向。

## 一份多腿上界

设 $Z=\sum_i(U_i+V_i)$。在预定的窗表上，
$$
              \int \nu(e^{z_Z+\bar z_Z})\,d\mathcal M
                                \lesssim_t e^{C k} .
$$
如[有荷表的一根腿退火](diagonal.md#余腿退火)，消去右分母，放开总荷及辅助展开，补回第一层。所得原图正实磁场指数矩有此上界，因为 $G_\pi(Z,Z)\le 2k$，辅助窗方差一致有界，原图有[次高斯界](../../continuity/response-volume.md)。除去 $O(e^{-Bk})$ 例外，便有
$$
        \nu\left(\prod_{\lambda\in I} z_{f_\lambda}
                               \prod_{\mu\in J}\bar z_{g_\mu}\right)
                        \le e^{C_* k} .                            \tag{2}
$$
这里正、负腿各自可从 $2k$ 枚带标号的窗任选子集，允许两子集重叠。每枚窗还可逐点缩小为非负子窗。确实它们的积分至多是指数展开的一个非负项，每个标号每种方向只用一次，故无阶乘。以下只在 (2) 成立的表上工作。

## 近对角矩阵的多腿下界

设 $m$ 对非负窗给出 $C_{ij}=A(f_i,g_j)$，主元 $p_i=C_{ii}>0$。若有单位 $a_i>0$ 使
$$
           M_{ij}=\left(\frac{a_i C_{ij}}{a_j p_i}\right)^{1/2}
$$
的各行非对角和至多 $1/8$，则
$$
        \nu\left(\prod_{i=1}^m z_{f_i}\bar z_{g_i}\right)
                                  \ge 4^{-m}\prod_i p_i .          \tag{3}
$$

先把正腿乘 $a_i/p_i$，负腿除以 $a_i$，使开根二点初值为 $M$。逐对把两腿放入背景，按新背景的配分重归一。若当前的开根二点为 $D$，下一次放入编号 $j$ 后，余下各项满足
$$
           |D'_{il}-D_{il}|\le D_{ij} D_{jl}/D_{jj}.
$$
这是[四标签三角式 (1)](../../large-charge/labelexchange.md#三角不等式)。这里固定计数、可见实场、非正可见二次势与已放入的磁腿均允许，因[同一个齐次四变量核](../splice/cancel.md#有限图上的消去)仍实稳定。其二次式至多一个正方向，按引文的行列式公式即得。标号可用窗，窗的支撑不需要互离。

令 $E=M-\mathrm{Id}$。只要此前每次用的对角均至少 $1/2$，任一余项相对初值的总改变量至多为
$$
                          \sum_{n\ge2} 2^{n-1}(E^n)_{il}.
$$
事实上递归展出改变量，各项对应从 $i$ 到 $l$、中间只用已放编号的步列，步权为 $E$。每次连接在新放编号，故步列里最后放入的中间编号只出现一次，左右两段又各自唯一递归，无重复系数。每个连接付二。上式的行和小于 $1/2$，归纳知所用对角始终至少 $1/2$。把各次重归一的因子相乘并恢复单位，即得 (3)。

## 有序主元

以下取 $\lambda=H/4$。先给出一条只用 (2)、(3) 的估计。非负矩阵 $C_{ij}=A(f_i,g_j)$，各正腿为 $U_i$ 的子窗，各负腿为 $U_j$ 或 $V_j$ 的子窗。允许限制在重排后的任一共同子表，仍记原有序号。取固定 $M_0\ge1$，假设
$$
       C_{ij}\le M_0 e^{\lambda}e^{-H(i-j)}\qquad(i>j).
$$
$\lambda$ 对 $M_0$ 足够大时，除至多 $2C_* k/\lambda$ 行，其余行有
$$
                  C_{ij}\le e^{\lambda(1+j-i)}\qquad(j\ge i).        \tag{4}
$$

确实，取第一枚违反 (4) 的行 $i$，在全部 $j\ge i$ 中选择使 $C_{ij}e^{-\lambda(j-i)}$ 最大的 $j$，以 $(i,j)$ 为主元，跳过至 $j$ 为止的所有编号，继续取严格在其后的第一枚违反行。记主元依次为 $(i_h,j_h)$，$h=1,\ldots,m$。各自有 $p_h=C_{i_h j_h}>e^{\lambda(1+j_h-i_h)}$。在 (3) 中配正腿 $f_{i_h}$ 与负腿 $g_{j_h}$，取 $a_h=e^{\lambda(j_h+h)}$。对 $l>h$，由最大性，
$$
       \frac{a_h C_{i_h j_l}}{a_l p_h}\le e^{-\lambda(l-h)}.
$$
对 $l<h$，由下三角界和 $i_h-j_l\ge h-l$，
$$
       \frac{a_h C_{i_h j_l}}{a_l p_h}
         \le M_0 e^{-3\lambda(i_h-j_l)+\lambda(h-l)}
         \le M_0 e^{-2\lambda(h-l)} .
$$
所以开根后的行和符合 (3) 的要求。同一方向的标号从不重复，由 (2)、(3) 得
$$
    \tfrac12\lambda\sum_{h=1}^m(1+j_h-i_h)
            \le\sum_{h=1}^m\log(p_h/4)\le C_* k .
$$
被跳过的违反行都在这些整数区间中，证得所称估计。

## 对每一列截取

令 $c_i=\sqrt{b_i L_i}$，取 $H_i=U_i\mathbf1_{E_i}$、$D_i=V_i\mathbf1_{F_i}$ 及
$$
   \alpha_i=\inf_{x\in E_i} r_x/c_i,\qquad
   \beta_i=\sup_{x\in E_i} r_x/c_i,\qquad
   T=4 e^\lambda/\tau .
$$
可在各自的窗支撑内取下确界及上确界。为避免使用有向自配的概率解释，选取 $P_i=H_i\eta_i$，其中 $0\le\eta_i\le1$，使
$$
 \begin{aligned}
       A(P_i,x)&\le T c_i &&(\eta_i(x)>0),\\
       A(P_i,x)&\ge T c_i &&(\eta_i(x)<1)
 \end{aligned}                                                      \tag{5}
$$
在 $H_i$ 的支撑上成立。这个选择总能做到。用有限维单位立方体到自身的连续映射
$$
      \eta(x)\mapsto
        \min(1,\max(0,\eta(x)+T c_i-A(H_i\eta,x)))
$$
的 Brouwer 不动点即可，两种不等式都在同一个子窗上使用。

对于任何非负窗 $g$，在 [有向反平均值 (1)](report.md#结论) 中以 $w,g$ 作两端，取速率 $d_x=P_i(x)/r_x$，在其余点取零。分子是 $A(P_i,g)^2$，分母为
$$
          \sum_{x:P_i(x)>0}\frac{P_i(x)}{r_x}
                           A(P_i,x) A(x,g)
                     \le \frac{T}{\alpha_i}A(P_i,g).
$$
若同一个点同时在数张窗的支撑上，此处只在第 $i$ 张窗内计算。于是
$$
 \begin{aligned}
       A(P_i,H_j)&\le C T e^{-H(i-j)} &&(i>j),\\
       A(P_i,D_j)&\le C T e^{-2H}(L_i L_j)^{-5/2}\, t_j/t_i
                                      &&(\text{所有 }i,j).
 \end{aligned}                                                       \tag{6}
$$
首式用 $A(w,H_j)\le\beta_j\le e^{-H(i-j)}\alpha_i$，次式用 $A(w,D_j)\le e^{-H}L_j^{-7/2}t_j$ 和 $\alpha_i\ge e^H L_i^{5/2}t_i$。零项也满足两式。

## 从留下的窗中抽点

对 (6) 的两张矩阵分别应用 (4)，第二张的下三角界用 $t_{i+1}\ge e^H t_i$。取 $M_0$ 只依赖 $\tau$。$\lambda$ 充分大，至少留下 $k/2$ 枚共同编号 $I$。第一张的对角于是有
$$
       e^\lambda\ge A(P_i,H_i)
           \ge T\sum_{x\in E_i} (1-\eta_i(x))u_i(x),
                       \qquad i\in I ,
$$
其中用 (5) 第二行和 $H_i=u_i\mathbf1_{E_i}/c_i$。所以 $c_i P_i$ 的总质量至少为 $\tau/2$。第二张在 $i\le j$ 时用 (4) 的四分之三次幂乘 (6) 的四分之一次幂，在 $i>j$ 时只用 (6)。由 $t_i/t_j\le e^{-H(j-i)}$ 于 $i\le j$，得到
$$
      \sqrt{L_i L_j}\,(t_i/t_j)^{1/2} A(P_i,D_j)
              \le C_\tau e^{-\lambda}e^{-\lambda|i-j|/4}
                           \qquad(i,j\in I).                        \tag{7}
$$
例如 $i\le j$ 时，距离项至多为 $e^{3\lambda(j-i)/4} e^{-H(j-i)/4}$，而 $L_i L_j$ 的幂为 $1/2-5/8<0$。

在 $i\in I$ 中，独立从 $P_i,D_i$ 的归一化抽取 $x_i,y_i$，置 $g_i=G_\pi(x_i,y_i)$。由于 $g_i\ge b_i$，用 Jensen 和 (7) 得到
$$
       \mathbb E\sum_{i,j\in I}
           \left(\frac{\sqrt{t_i}\,A(x_i,y_j)}
                        {\sqrt{t_j}\sqrt{g_i g_j}}\right)^{1/2}
                \le C_\tau e^{-\lambda/2}|I|.
$$
故取 $\lambda$ 充分大，有至少一半概率使总和小于[逐对缩放 (2)](scale.md#结论)的 $\eta_0 |I|$。要在原先固定的各窗 $u_i,v_i$ 上独立抽点，只需将这个成功概率下调到 $\tfrac12(\tau^2/2)^k$，因为 $c_iP_i\le u_i,\ c_i D_i\le v_i$，相应的质量至少为 $\tau/2,\tau$。其余编号任取原分布。

成功事件只检验存在一份至少半数的子表和正单位使缩放和小于门槛，已不涉及 $w$ 和任何自选窗。故可对每张记录用上述概率下界，再对预定抽点逐表使用[逐对缩放](scale.md)，下降率预取 $B+\log(2/\tau^2)+1$。与 (2) 的例外合并，得到 (1) 的排除。无需对重排或阈值的数目取并。交换角方向时翻转整张表，镜像平方和正多腿上界照用。

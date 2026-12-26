# 一步能量与真面残余预测的直接等价

**研究推导，待复核。** 三维最近邻零场自由 XY，$\beta_\chi$。以下的能量比较不要求标准柱曲率界，也不要求磁场极限。选 $D=(-3,-1)\times(-1,1)^2$ 和关于格面 $x_1=0$ 的镜像 $\vartheta D$。取 $RD$ 上任意实记录 $|F|\le1$，再给本盒内任意资料 $U$，例如若干磁窗的分箱。记
$$
  V=F-\mathbb E[F\mid U],\quad
  g=\mathbb E[V\mid X_0],\quad
  B_R(V)=\mathbb E[g^2],\quad
  E_R(V)=\tfrac R2\,\mathbb E|g(X_0)-g(X_1)|^2 .
$$
$X_t$ 为第一坐标 $t$ 的整张真格层，$g$ 在相邻层用同一组横向编号。于是
$$
     \boxed{\qquad
        B_R(V)\le C\sqrt{E_R(V)},\qquad
        E_R(V)\le C\sqrt{B_R(V)} .
      \qquad}                                                       \tag{1}
$$
一切常数与所选资料无关。故[真盒的磁压缩检验 (P)](../entropy/grid.md#同一立方体的镜像二次式)等价于其中将 $B_R$ 原样换成 $E_R$，只在同一格距和同一分箱上计算一步。也可用 (1) 估计任何其它本地记录的预测残余。

## 非负离散导数

令 $P$ 为[整面正转移](../../ward/flux/cone.md#联合谱的下界)，$\mu_R(j/R)$ 为右盒再外移 $j$ 格后两盒的真角联合律，右盒用左盒镜像的固定编号。由[整层 Markov 性](../../ising-ii/plane.md)，
$$
        b_j:=\int V\otimes V\,d\mu_R(j/R)
                   =\langle g,P^j g\rangle\quad(j\ge0),
        \qquad b_0=B_R(V),\quad R(b_0-b_1)=E_R(V).
$$
$\operatorname{spec}P\subset[0,1]$，所以 $b_j$ 非负、不增且凸。$V$ 中心化，故由[任意块最大相关](../../continuity/maximal.md#反射正性的任意块最大相关界)，$b_j\le CR/j$，$j\ge C_0 R$。于是
$$
                    b_0\le (j/R)E_R(V)+CR/j .
$$
$E_R(V)$ 小时取 $j$ 在 $R/\sqrt{E_R(V)}$ 附近，零时送 $j\to\infty$，得 (1) 第一式。对于第二式，$g=P^l g_0$，$l=\lfloor R/2\rfloor$，$\|g_0\|_2\le1$，因为记录离零面有足够余量。故
$$
             E_R(V)\le \|g\|_2\|R(1-P)P^l g_0\|_2
                       \le C\|g\|_2 .
$$

还有一项无需取两个相邻预测函数之差的写法。取跨 $X_0,X_1$ 每条键的辅助高斯
$$
            T_i=\sqrt{\beta_\chi}(s_{0,i}+s_{1,i})+N_i .
$$
对有限横截面的无限长柱，给定 $T$ 后左右相互独立且互为反射，故
$$
             E_R(V)=R\left(\mathbb E g^2-
                                 \mathbb E|\mathbb E[V\mid T]|^2\right)
                    =R\,\mathbb E\operatorname{Var}(g(X_0)\mid T).
$$
对无限真面不需交换辅助无限角表的条件平均和热力学极限，下面说明如何直接理解此式。

给定全部 $X_0,X_1$，按上式用独立高斯产生整张 $T$。在关于相邻两层中间键面反射对称的有限自由盒中，$X_0,X_1$ 给定 $T$ 后的条件律相同且独立。工作于固定 $R$，这一独立性若要传到无限格，需控制条件平均的极限。为避免额外假设，可以只在有限横截面无限长柱中用上式，随后令横截面增大。此时配对 $b_0,b_1$ 由各自有限支撑的镜像直接收敛，故辅助方差的数值极限给出同一个 $E_R(V)$。

## 不用曲率的一项充分条件

以下选择一条磁场收敛子列，取两盒有限磁窗分箱 $U_k$ 逐级加细，联合极限各格边界概率为零。取两盒独立真实边缘的积为 $q_R$，定义
$$
          D_R=R\frac{d(\mu_R(1/R)-\mu_R(0))}{dq_R},\qquad
          D_{R,k}=\mathbb E_{q_R}[D_R\mid U_k,U'_k],
$$
右侧用镜像同一份分箱。对任一 $1<p<\infty$，若
$$
           \limsup_R\int |D_R|^p\,dq_R
               \le\lim_{k\to\infty}\liminf_R
                                \int |D_{R,k}|^p\,dq_R<\infty ,      \tag{2}
$$
则 (P) 在此列成立。事实上 Jensen 使两侧必然相等，$L^p$ 的一致凸性给
$$
                     \lim_k\limsup_R\|D_R-D_{R,k}\|_1=0 .
$$
具体地，若差的 $p$ 阶范数沿某对角列不小，两函数范数的上界可趋向同一个数，算术平均的范数却至少为投影 $D_{R,k}$ 的范数。先对每个 $k$ 让 $R$ 足够大，使投影范数接近相应下极限或更大，这与一致凸性矛盾。因 $V$ 在每一边都消掉了本侧分箱，
$$
         E_R(V)=-\int V\otimes V\, (D_R-D_{R,k})\,dq_R
                         \le4\|D_R-D_{R,k}\|_1 .
$$
用 (1) 即得结论。(2) 还可用投影前后的一阶误差直接代替。这里未由格点估计给出任一 $p>1$ 的有界性，也未以 (P) 推出 (2)。

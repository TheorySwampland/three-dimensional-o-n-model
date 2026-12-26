# 割面上未指定外荷的首中算子

**研究推导，待复核。** 任意零场有限连通铁磁 XY 图。选非空边界 $S$ 及内点 $x\notin S$。这里直接保留一侧的全部边界 Fourier 指标，因而同一组算子可搭配不同的外部图。另见[双副本首中](../separated/first.md)及[两个外端的交换](../separated/exchange.md)。

## 无外图的分解

设 $\mathcal C_j=\{r\in\mathbb Z^S:\sum r=j\}$。仍用点表示一枚单位荷。令 $Z(P)$ 表示未归一的角荷积分，定义
$$
       a_r=Z(x-r),\quad r\in\mathcal C_1,
       \qquad b_s=Z(-s),\quad s\in\mathcal C_0 .
$$
令 $M_v$ 把零荷向量移到一荷空间，$(M_v b)_r=b_{r-v}$。这些向量均有任意指数加权的绝对可和性，由边重数的阶乘展开直接得到。

对每个 $v\in S$ 存在正测度 $\nu_v$ 和非负向量 $c_\lambda$，使
$$
 \boxed{\qquad
       a b^*=\sum_{v\in S}M_v A_v,\qquad
       A_v=\int c_\lambda c_\lambda^*\,d\nu_v(\lambda).
       \qquad}                                                       \tag{1}
$$
这里仍用未归一权。$A_v$ 逐项非负且半正定，$A_v(s,t)\le\min(a_{s+v}b_t,a_{t+v}b_s)$。特别每个 $A_v$ 都是迹类算子，在两个指标上同时作任意实指数加权后仍如此。

为证 (1)，在 $a_r b_t$ 中两份物理源取 $x-r,-t$。合计副本编号，给两套箭头，$\alpha$ 在第二份反向，$\eta$ 保持。只有内点作 $\alpha$ 入出均匀配对，含 $x$ 的正端头。沿这个端头的段在首次到达 $S$ 的点 $v$ 停止，因为内部没有其它外腿。披露该段和其 $\eta$ 方向，记 $\eta$ 段散度为 $Q$，
$$
                      q=(x-v-Q)/2.
$$
它是整数荷。移去该段，余下两方向的散度为 $v-r+t$ 及 $x-r-t-Q$，故两份物理源为 $q-(r-v)$ 与 $q-t$。各内点所用 $h>0$ 次配对按[删环积分](../../ising-i/trace.md#真空删环)保留变量 $p=\sqrt u$，积分权 $(1-u)^{h-1}du/(h-1)!$。未用的点及边界点均取 $p=1$。余图两份共用耦合 $p_i p_j J_{ij}$，故
$$
                  c_\lambda(s)=Z_p(q-s).
$$
消去已选副本后余边恢复原阶乘，$\nu_v$ 收入所选边的 $J_e/2$、方向计数和上面的积分。它不含 $r,t$。这给出 (1)。边界上原来就不作配对，无须补边界重数乘子。对界面内的边可以任意预分配其两侧的非负边强，证明不变。

若补上外图，无源和外点 $y$ 的一荷边界向量分别为 $b',a'$，则 $G_{xy}=(a',a)/(b',b)$。两份整图一份源 $x-y$、另一份无源时，首中 $v$ 的质量正是
$$
           \frac{(a',M_v A_v b')}{(b',b)^2}.
$$
将第二份换成 $v-z$ 时，把 $b'$ 换成 $M_v^* a'_z$，就得所引交换核。若两侧互为镜像、$y$ 是镜像点，令 $D_v=M_v A_v$。指定从两端分别首中 $v,w$ 的质量是
$$
 \frac{\operatorname{tr}(D_v^*D_w)}{\|b\|^4}.
$$
这是逐项非负的 Gram 矩阵，两段分别只在本侧开内部配对。在同一界面点停止也不需修正。对所有 $v,w$ 求和得 $\|a\|^2/\|b\|^2$。

## 一枚荷的随机位置

对任意 $h\in\mathbb R^S$，按 $a_r e^{h\cdot r}$ 和 $b_t e^{h\cdot t}$ 分别归一得到两份荷表律。令 $R,T$ 为有这两律的**独立**样本。可扩充概率空间，取 $V\in S$ 和一份记录 $\lambda$，使
$$
              R=U+V,\qquad U,T\text{ 给定 }(V,\lambda)
                            \text{ 后独立同律}.                      \tag{2}
$$
事实上取 $V=v,\lambda\in d\lambda$ 的概率正比于
$e^{h_v}(\sum_s c_\lambda(s)e^{h\cdot s})^2 d\nu_v$，其后按 $c_\lambda(s)e^{h\cdot s}$ 归一独立选两份。由 (1) 得所需独立边缘。特别 $U$ 本身服从无源律，$R,U$ 只差一枚随机正荷。

置 $a(u)=\sum a_r u^r$，$b(u)=\sum b_s u^s$，$F(u)=a(u)/b(u)$，$f(h)=\log F(e^h)$。有
$$
 \begin{aligned}
  \nabla f(h)&=\mathbb E V=:\pi,\\
  \nabla^2 f(h)&=\Sigma-2\operatorname{Cov}(\mathbb E[U\mid V,\lambda]),
       \qquad \Sigma=\operatorname{diag}\pi-\pi\pi^*,\\
  -\Sigma&\preceq\nabla^2 f(h)\preceq\Sigma.                         \tag{3}
 \end{aligned}
$$
第二式由 $0=\operatorname{Cov}(R,T)$ 得到。具体地 $m=\mathbb E[U\mid V,\lambda]$ 满足 $\operatorname{Cov}(V,m)=-\operatorname{Cov}(m)$，于是 $\Sigma-\operatorname{Cov}(m)=\operatorname{Cov}(V+m)\succeq0$。再计算 $\operatorname{Cov}(R)-\operatorname{Cov}(T)$ 即可。

## 实势的变分式

$F$ 在正正交象限上非减、正齐次、凹。更准确地，令
$$
   H_v(u)(\lambda)=\frac{\sum_s c_\lambda(s)u^s}{b(u)}
              \in L^2(\nu_v),\qquad H(u)=\bigoplus_v H_v(u).
$$
令 $\mathcal L$ 为所有 $H(w)-H(\mathbf1)$ 的闭线性张成，$w$ 遍历正象限。则
$$
 \boxed{\quad
       F(u)=\min_{d\in H(\mathbf1)+\mathcal L}
                       \sum_v u_v\|d_v\|^2,\qquad d_{\min}=H(u).
       \quad}                                                        \tag{4}
$$
对 (1) 分别代入 $u^r,w^t$，得
$$
         F(u)=\sum_v u_v\langle H_v(u),H_v(w)\rangle .
$$
在 $w=u$ 时给出能量，其余 $w$ 给出加权正交。故对任意正 $w$ 还有精确的凹性余量
$$
 F(w)+\nabla F(w)\cdot(u-w)-F(u)
                        =\sum_v u_v\|H_v(u)-H_v(w)\|^2.
$$
这里 $\partial_{w_v}F(w)=\|H_v(w)\|^2$，可取一阶极限或直接用支撑面。正交变分与 (3) 中的二阶协方差表达式都只用有限图，不要求边界对称。

例如取 $u_v=e^{\mathrm i\theta_v}$，此时 $F(u)$ 是固定这些边界角后的 $\langle z_x\rangle$。$b(u)>0$，因为它是固定边界角的内图配分。$H(u)$ 取复值，仍属于复化的仿射空间，由各指数加权的绝对收敛及实正象限上的解析延拓可得。对 (1) 代入 $u,\bar u$ 得
$$
                F(u)=\sum_v u_v\|H_v(u)\|^2 .
$$
因而若全部边界角（允许共同转动）在 $[-\alpha,\alpha]$ 内，$0\le\alpha<\pi/2$，有
$$
 \cos\alpha\, F(\mathbf1)\le \Re F(u)\le |F(u)|
                                    \le F(\mathbf1)/\cos\alpha .
$$
确实由 (4) 有 $\|H(u)\|\ge\sqrt{F(\mathbf1)}$，另一边在 (1) 取 $u,\mathbf1$ 得 $|F(u)|\le\|H(u)\|\sqrt{F(\mathbf1)}$。共同转动时右侧读数先减去共同相位。这里的扇形限制不能直接删掉。尤其 (4) 本身没有给出随机整层边界角下的线性投影占比。

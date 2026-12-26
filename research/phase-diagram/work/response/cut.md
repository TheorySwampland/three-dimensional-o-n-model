# 按同号二荷截去后验磁化过大的终点

研究推导，待复核。三维最近邻 XY，$\beta_\chi\le\beta\le\beta_c$。用[同温小场上界](planar.md)的 $M=M_\beta(h)$、$\ell=\log(2/h)$、$1<p<3/2$ 和 $q$。记
$$
       Q=Q_\beta(h)=\mu_h(\cos 2\theta_0),\qquad
       R=\left\lceil (A_0\ell/M^2)^{1/p}\right\rceil,\qquad
       T=(Q/M)^{1/3}.
$$
有 $M^4\le Q\le M^2$。下界用[整数荷平方下界 (2)](../../../ising-to-o-n/work/embedding/charge-axis.md#整数电荷的二次幂下界)，上界可用[只留同号腿 (2)](../../../ising-to-o-n/work/xy-cft/amplitude/source.md#把二荷窗的矩带入正场)，后者只需有限图那一步。

## 结论

若同温零场 $G_\beta(x)\ge c(1+|x|)^{-q}$，则
$$
      M^{1+(14+4q)/p}\le C h T^2 \ell^{(3+2q)/p}.
                                                                    \tag{1}
$$
若有固定 $s<\beta$ 满足 $G_s(x)\ge c(1+|x|)^{-q}$，则
$$
      M^{3+(8+4q)/p}\le C_s h T^2 \ell^{2q/p}.                      \tag{2}
$$
由 $T\le M^{1/3}$，[二点下界的适用范围](radius.md)和 $p>1$，可取某个 $\epsilon>0$ 使
$$
 \boxed{\qquad
       M_{\beta_c}(h)\le C h^{3/61+\epsilon},\qquad
       \beta_\chi<\beta_c\ \Longrightarrow\
          M_{\beta_c}(h)\le C h^{3/49+\epsilon}.
        \qquad}                                                     \tag{3}
$$
前者在 (1) 取 $q=3/2$，此处包括 $\beta_\chi=\beta_c$，调用[临界自由 XY 的逐点下界](../../../ising-to-o-n/work/xy-cft/axis/strict.md)。移走右端的 $M^{2/3}$ 后左端幂为 $1/3+20/p<61/3$。若仅用较早的 $q=2$，仍有 $3/67+\epsilon$。后者在 (2) 取 $s\in(\beta_\chi,\beta_c)$、$q=3/2$。两式均针对磁化起点本身，常数可依赖固定温差。具体应用 (1)、(2) 时可对 $T$ 换用任何上界。

## 后验下尾

固定任一匹配及其入选表，在 $e=ij$ 以外的入选键上读[高斯长度](radius.md#结论)。记 $m_y,F^\circ_{yz}$ 为后验磁化、点积。假设存在不依赖长度的 $B\subset i+Q_R$，$n=\#B\ge\#Q_R/2$，满足
$$
                    F^\circ_{iy}\ge f>0\quad(y\in B)
$$
对全部长度成立。则在固定 $h$、先送体积时，
$$
                   \Pr(m_i<c f/T)\le h^2+o_V(1).                   \tag{4}
$$
这里余量与 $B$、匹配及 $f$ 一致。

确实，给定长度后对同一图有 $m_y^4\le\mu(\cos2\theta_y\mid\text{已读长度})$。平均长度严格还原原图。若 $E=\{m_i<c f/T\}$ 的概率至少 $h^2$，由[后验格条件与和的集中](radius.md#低磁化事件上的块和)，
$$
 \begin{aligned}
       \mathbb E[m_y^4\mid E]&\le Q+o_V(1),\\
       \mathbb E\left[n^{-2}\sum_B F^\circ_{yz}\mid E\right]
                     &\le C M^2+o_V(1),\\
       \mathbb E\left[n^{-1}\sum_B m_y\mid E\right]
                     &\ge M/3-o_V(1).
 \end{aligned}
$$
第二行求 $y,z\in B$。前两行用递减事件，末行由未条件化的失败概率至多 $h^4+o_V(1)$，取 $A_0$ 足够大及 $h$ 小。选一个充分大的固定 $D$，令 $B'=\{y\in B:m_y\le DT\}$，则去掉的磁化在 $E$ 下的平均至多为
$$
          (Q+o_V(1))/(D T)^3=M/D^3+o_V(1).
$$
逐张表用[多终点 Gram (6)](radius.md#在同一个条件图上合用全部终点)，权重取 $\mathbf1_{B'}(y)/F^\circ_{iy}$，仍除以原来的 $n$，得到
$$
      \left(n^{-1}\sum_{B'}m_y\right)^2
                 \le 2m_i\,\frac{DT}{f}\,n^{-2}\sum_{y,z\in B}F^\circ_{yz}.
$$
取 $E$ 下期望并对左端用 Jensen，选 $c$ 足够小即矛盾，得 (4)。此处可以在 Gram 式中逐表选择 $B'$，前一步的块和集中只用于预先确定的 $B$。

## 两种匹配

记 $\mathcal C_\beta(h)$ 为偶周期盒上任意有符号键能和的方差与系数平方和之比的上确界，再取体积趋于无穷的上极限。[径向分部的末步](radius.md#传回真实能量)中，(4) 给出一条入选键的平均代价至多
$$
                     C T^2 f^{-2}+C h^{4/3}+o_V(1),
$$
其中例外事件上用 $h^{-2/3}$。分两种情形。

* [自由链分组](color.md)提供 $f=c R^{-q}$ 及 $O(R^{3-p}\log(2R))$ 组。故 $\mathcal C_\beta(h)\le C T^2 R^{3-p+2q}\log(2R)$。
* 取[有三步绕路的匹配](detour.md#只在一组内删除)，以固定小概率 $a=c_2(\beta-s)$ 入选。条件于 $e$ 入选，设 $f_y$ 是删掉其它入选边后，原图零场下 $i$ 至 $y$ 的点积。由 Ginibre，$F^\circ_{iy}\ge f_y$。取 $f$ 为 $i+Q_R$ 内 $f_y$ 的一个中位数，$B$ 取不小于该数的点。由[负矩 (2)](detour.md#只在一组内删除)，
  $$
       \mathbb E[f^{-2}\mid e\text{ 入选}]
           \le \frac{2}{\#Q_R}\sum_{y\in i+Q_R} G_{s,L}(y-i)^{-2}
           \le C R^{2q}+o_V(1).
  $$
  此处 $G_{s,L}$ 是未删偶周期盒的点积，只需以装得下的自由盒从下控制，固定 $R$ 送体积。与[随机抽取再合并](detour.md#随机抽取高斯长度)相同，$\mathcal C_\beta(h)\le C_s T^2 R^{2q}$。

两种情形的误差项均可吸收，因为 $T\ge M$ 且 $q\ge p$。

## 两个非零场

取 $t<h$ 使 $M_\beta(t)=bM$，其中 $b>0$ 足够小且固定。对 $t\le u\le h$，$Q_\beta(u)\le Q$ 由 Ginibre，故 $T(u)\le b^{-1/3}T$，$R(u)\le C_b R$ 由[场区间的选择](planar.md#只沿这段场强积分)。同文 (2) 和最后的方差积分给
$$
             M^{4+8/p}\le C h M\sup_{t\le u\le h}\mathcal C_\beta(u).
$$
代入两条上界恰得 (1)、(2)。这里没有依据某一正场下的温度单调性把该场的比热上界用在其它场强。

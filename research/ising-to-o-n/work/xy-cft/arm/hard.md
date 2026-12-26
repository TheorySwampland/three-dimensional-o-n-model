# 真实硬端开路的带场损失只付二次磁化

**研究推导，待复核。** [两层差响应的单层投影](project.md#非负切段核)与[双层增边下界](../charge/difference.md#层间增边的有限图比较)合用，可以在两枚任意硬端间对真实横向路直接控制带场点积的非负损失。与在体窗加一次纵场相比，弱磁化的费用是二次的。没有对余图的带场横向核假设单调性。

## 有限图

有限铁磁单位圆图，两组非负标签 $u,v$，$h=u+v$，$m_i=\langle X_i\rangle_h$，$K_h(i,j)=\langle Y_iY_j\rangle_h$，$G=K_0$。实色横路 $\mu_{uv,h}$ 的质量为 $T=K_h(u,v)>0$，归一后期望记作 $\mathbb E_*$。路径削弱为 $p$。令
$$
 C_{ij}=\langle s_i\cdot s_j\rangle_h,\qquad
 C^p_{ij}=\langle s_i\cdot s_j\rangle_{p,h}
$$
均含当前振幅。取任意非负权 $\lambda$，置 $A=\operatorname{diag}(\sqrt{\lambda_i})$，$H=A G A$，$b=A m$。给定常数 $C_0$，假设
$$
     \|H\|_{\rm op}\le1/2,\qquad
     \operatorname{tr}(H^2)+\|b\|^2\le C_0 .
$$
有仅依赖 $C_0$ 的 $C_1$ 使
$$
 \boxed{\begin{split}
 \mathbb E_* \bigg[
   &\min\!\left(1,\sum_i\lambda_i(1-p_i^2)\right)
      +\sum_i\lambda_i m_i(m_i-m_{p,h}(i))\\
   &+\sum_{ij}\lambda_i\lambda_j C_{ij}(C_{ij}-C^p_{ij})
                 \bigg]\le\frac{C_1}{T}\sum_i\lambda_i m_i^2 .
 \end{split}}                                                       \tag{1}
$$
三项各自逐路非负。还可在最后一项加入同号读数
$\sum_{ij}\lambda_i\lambda_j M_{ij}(M_{ij}-M^p_{ij})$，其中 $M_{ij}=\langle\cos(\theta_i+\theta_j)\rangle_h$，余图也计入两端振幅。

证明时在两层各给场 $h$，加竖边 $\lambda$。用[投影公式 (3)](project.md#非负切段核)的第一式和[双层比较 (2)](../charge/difference.md#层间增边的有限图比较)，
$$
  T\,\mathbb E_*\left(1-d_\lambda(p)\frac{B_{p,1}}{B}\right)
          \le T-K^-_\lambda(u,v)
          \le 2\sum_i\lambda_i m_i(\lambda)^2
          \le 8\|b\|^2.
$$
最后一步用[层间行和](fluctuation.md#层间角曲率的下界)的 $A m(\lambda)\le(I-H)^{-1}b$，故只需未耦合的磁化。上式左端分别控制 $1-d_\lambda(p)$ 和 $(B-B_{p,1})/B$。前者至少为第一项的固定倍数。由[正指数高斯上界](count.md#未改权的指数矩)，$B\le\exp(C C_0)$。

对 $B$ 和 $B_{p,1}$ 的展开逐次相减。每个次数的每个竖边位置表，其差都非负。事实上将层间点积改写为两项复荷，取两份物理期望后，各自是按给定荷表的实余弦矩，且均随振幅、内边及纵场增大而不减。不同非负纵场可接到同一个自由幽灵点后用 Ginibre。于是保留一次和二次项即有
$$
 B-B_{p,1}\ge\sum_i\lambda_i m_i(m_i-m_{p,h}(i))
    +\tfrac14\sum_{ij}\lambda_i\lambda_j
        [C_{ij}(C_{ij}-C^p_{ij})+M_{ij}(M_{ij}-M^p_{ij})] .
$$
第二次中每对层间点积给同号、异号两组，各占一半。合并即为 (1)。

## 一个三维体窗

设三维 $\beta_\chi$ 全格自由态有[非零全格距极限](../normalization.md)，$a_s^2=G_\infty(0,se_1)$，$\mathcal X_s=s^3a_s^2$。取边长 $s$ 的格点盒 $Q$，均匀概率 $f$，有限图可由全格删减。假设 $e^2=\sum_i f_i m_i^2/a_s^2\le1$。在 (1) 取 $\lambda_i=t f_i/a_s^2$，$t>0$ 固定充分小。由[严格指数](../endpoint/strict.md)有 $4\Delta<3$，故 $\sum f_i f_j G(i,j)^2\le C a_s^4$，所需两项矩阵条件一致成立。于是
$$
 \mathbb E_*\left[
     \min\left(1,\mathcal X_s^{-1}\sum_{i\in Q}(1-p_i^2)\right)
       +a_s^{-4}\sum_{ij}f_i f_j C_{ij}(C_{ij}-C^p_{ij})
                     \right]\le C e^2/T .                           \tag{2}
$$
若在 $Q$ 内还有 $G(i,j)\ge c_0 a_s^2$，以
$$
                   Z_Q(p)=(G-G_p)(f,f)/a_s^2
$$
记撤场方差损失，则
$$
             \boxed{\qquad
          \mathbb E_* (2Z_Q-e^2)_+\le C_{c_0} e^2/T .
             \qquad}                                                \tag{3}
$$
确实 $C_{ij}\ge 2G(i,j)$，而 $C^p_{ij}\le 2G_p(i,j)+m_i m_j$，由[纵向协方差及带场核上界](vacuum.md#记号与抽路)。先用 $C_{ij}\ge2c_0 a_s^2$ 抽出一因子，再用 $\sum_{ij} f_i f_j m_i m_j\le a_s^2 e^2$ 即可。盒内二点下界例如可由[全格留盒实路](../channel/landing.md#在有限柱内保留一份探针)取得。无此下界时，由 $C_{ij}\ge C_{ij}-C^p_{ij}\ge0$ 和 Jensen，(2) 也给 $\mathbb E_* (2Z_Q-e^2)_+^2\le C e^2/T$。

因而对任意预定窗列 $Q_j$ 和 $b_j>0$，有
$$
       \Pr_*(\exists j:\ 2Z_{Q_j}\ge e_j^2+b_j)
                            \le \frac C T \sum_j \frac{e_j^2}{b_j}
$$
只要每一窗都满足 (3) 的共同常数。此时允许看完整条路后挑选测试窗。若一张横截面需要 $(R/s)^2$ 个候选窗，代入[一臂上界](../charge/soft.md#一臂与软场)，固定阈值的右端至多为 $C T^{2\theta-1}(R/s)^{2-2\Delta+\epsilon}$。这仍有横截面积代价，且需先保证 $e_j$ 足够小。

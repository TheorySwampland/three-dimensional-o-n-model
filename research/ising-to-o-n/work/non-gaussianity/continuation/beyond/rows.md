# 一份报告上各根分别选时，及原精度的下界

**研究推导，待复核。** [公共时钟](../further/clock.md)中普通桥密度的负矩花费 $\exp(C_p T^2)$，一访则没有任意阶负矩界。下面允许每根用自己的时钟。这样两者都能除，费用上界改为 $\exp(C_p T)$，另用[增长剂量估计](strength.md)算出原时间的进度。代价是费用的分档也变了。

## 逐行停时仍然可以相加

先在[反向选档](../further/horizon.md#随机选档与判据)的有限图上。给 $D$ 的各个 $Y$ 坐标读同一条布朗报告路径，原精度记作 $t$。在每一行 $i$ 选该路径通常增广过滤下的停时
$$
             0=t_{i,0}<t_{i,1}<\cdots<t_{i,K}\le T_* .
$$
先要求相邻档差有确定正下界，末档后另给真实 $Y$。可用全体 $D$ 的历史选时，各行之间不要求任何次序关系。用第 $i$ 行各自的时刻和信息，在该行定义[递推 (1) 及 $D_i$](../further/horizon.md#随机选档与判据)。则仍有
$$
                   \sum_{i\in D}(\mathbb E I_i)^2/D_i\le N^2\delta .
                                                                    \tag{1}
$$
其中 $I_i$ 是给定真实 $Y$ 的一访值。这里是一次共同实验，不能把每行另做一次的能量上界相加。

**证明。** 先将各停时向上取整到同一充分细的二进网格。按确定小步读完全部 $[0,T_*]$。取[逐批旋转 (1)、(2)](../../elliptic/layer.md#同时控制)的一组共同系数，保留接地和时间两项。对每行单独丢掉超过该行末档的小步。在一档内把小步报告梯度的这一分量按精度取平均，得到 $\bar b_{ij}$，它在该行当前档末可测。平方凸性给余下能量下界
$$
 \sum_i\mathbb E\left[
     u_i r_i c_i^2+
      \sum_j(t_{i,j}-t_{i,j-1}) I_i(c_i-\bar b_{ij})^2\right],
$$
$u_i$ 为原磁窗系数，$r_i$ 为给定真实 $Y$ 的普通桥。$c_i$ 也许还看了本行结束以后的报告。给定真实 $Y$ 和本行末档前的全历史将它投影，右侧不增，$\mathbb E[r_iY_i c_i]$ 不变。这时[单行二次型 (3)](../further/horizon.md#对接地项和各批的平方同时取对偶)直接适用，完全平方时只要求本档长度在本档结束可测。测试 $Y_i^2/2$，再令旋转误差趋零即得 (1)。去取整用[停时过滤的反向鞅极限](../further/clock.md#可直接代入选档的精度)，有限个根逐个取限。

## 按两个密度的变差计时

以下回到[三维可积二荷纪录、带正底的大窗及报告单位](strength.md#结论)。报告 $O(s)=s y_D+W(s)$，实际格点精度 $s/(ng)$。沿用该文 (6) 的 $B,R_i,\rho_i$，以及[带权散度](../further/cost.md#只在当前矩阵上加权)的 $U_i,\Lambda_i$。具体地
$$
  r_i^0=\mathbb E X_i M,\quad I_i^0=\mathbb E X_i Z_i M w_f,\quad
  d_i=I_i^0/r_i^0,\qquad U_i(s)=\widehat{X_iY_i M}/I_i^0 .
$$
$\Lambda_i$ 是后验一访二次型除以 $I_i^0$ 的最大特征值，$J_i=n\|K_{i,\cdot}\|^2$。普通桥预测 $y_i^\pi/d_i=U_i/R_i$，带一访分母的比为 $U_i/\rho_i$。取固定 $L>1+\sup B(0)$，定义
$$
      A_i(s)=\int_0^s\max(1,B(a)/L)\,da
                         +[\log R_i]_s+[\log\rho_i]_s,\qquad
      v_i(u)=A_i^{-1}(u).                                           \tag{2}
$$
二次变差可用高斯报告的创新公式计算。每个密度对数的变差率是相应偏置与原律对 $y_D$ 的两个预测之差的平方范数。故固定 $R$ 时速率连续且在 $[1,C_R]$，一致于周期图大小。每行持续读下去。

对 $T\ge1,\ p\ge1$，$\lambda$ 取原律、$\pi_i$ 或 $\mu_i$，有
$$
 \boxed{\displaystyle
 \mathbb E_\lambda\sup_{s\le v_i(T)}
   (1+B+J_i+\Lambda_i+|U_i|+R_i+R_i^{-1}+\rho_i+\rho_i^{-1})^p
                                               \le C_p e^{C_p T}.}   \tag{3}
$$
确实，直到该时 $\int B\le LT$，故由[去权及换律](../further/cost.md#去权及普通桥换律)的对数漂移、变差界和同文 (1)，原律下 $B,J_i,\Lambda_i,U_i$ 已有此界。对两个密度，各自的对数为鞅减去变差的一半，且变差至多 $T$。指数鞅及极大值界给所需正负矩。停时换律只乘末次密度，Hölder 即可。特别是 $U_i^2/\rho_i$ 和普通桥预测除以 $d_i$ 都有 (3)。

对任意 $s\ge1,\ a\ge0$，原律或普通桥下有
$$
        \Pr_\lambda\{v_i(C s^{1+\kappa}+C s a)<s\}\le C e^{-a}.
                                                                    \tag{4}
$$
这直接由[原路径上的尾界 (6)](strength.md#原精度路径上的矩阵和密度变差)代入 (2)。这里没有对 $U_i/\rho_i$ 的大值作截断。

若另假设 W 并沿[磁链子列](../../tensor/apply.md#结论)，对任意固定 $T$，$\sup_{u\le T}|v_i(u)-u|\to0$ 依概率，估计对移动的根一致（不在概率内取全体根最大值）。事实上公共时钟部分以趋一概率原速，由[公共时钟 (6) 及大窗补充](../further/clock.md#在普通桥下保留正确的振幅)，两密度在固定末时于一阶矩趋一，Doob 给整段依概率趋一。各密度在离开 $[1/2,2]$ 时停止后，末时在二阶矩趋一，等距式给停前二次变差趋零。故 (2) 的新增两项依概率趋零。由 (3) 和公共时钟结论，记 $c_i(s)=m_i^{\rm lin}(s)/r_i^0$，就有
$$
       \mathbb E_\lambda\sup_{s\le v_i(T)}
             |U_i(s)/\rho_i(s)-c_i(s)|^p\longrightarrow0            \tag{5}
$$
对三种律均成立。确实原律下 $U_i-c_i$ 在较长的公共时钟区间上由该文 (8) 控制，再用 (3) 乘逆密度并换律。只把 $c_i$ 当成确定时间公式在当前读数上的值。

## 费用在哪些时刻以后才可能发散

令 $u_j=2^{j-1}$，每行取 $t_{i,j}=v_i(u_j)/(ng)$。为避免与 $u_j$ 混淆，原磁窗系数改记 $u_i^{\rm mag}=f_i/\sqrt{ng}$。各项只用本行的历史，暂省行号，写
$$
 \begin{aligned}
  y_j&=y_i^\pi(v_i(u_j)),\quad y_0=0,\quad
  B_k^*=(y_k-y_{k-1})^2+
           \mathbb E_{\pi_i}[(y_k-y_{k-1})^2\mid\mathcal F_{k-1}],\\
  z_j&=u_i^{\rm mag}(1/t_{i,j-1}-1/t_{i,j})
       \frac{R_i(v_i(u_j))}{d_i\rho_i(v_i(u_j))},\quad
     e_j=\frac{z_j}{1+z_j}\quad(j\ge2),\qquad e_1=1,\\
  C_i[j]&=d_i^{-2}\mathbb E_{\pi_i}
             \left[e_j\sum_{k\le j} k^2 B_k^*\right].
 \end{aligned}
$$
由 (1) 和[单档概率上界 (10)](../further/horizon.md#保留大值事件与创新的相关)得
$$
       \frac1n\sum_{i\in D}\left(\sum_{j\ge1}C_i[j]\right)^{-1}
              \le C\delta,\qquad
          \sup_i\sum_{j\le m}C_i[j]\le C e^{C u_m}.                 \tag{6}
$$
第一式的行权为 $u_i^{\rm mag}r_i^0\asymp n^{-1}$。取限如[公共时钟的 (9)](../further/clock.md#可直接代入选档的精度)。具体地，固定 $R$ 后 $t_{i,j}\ge c_R u_j$，各密度对数的变差率均是有限坐标的似然积分之比组成的连续函数，逆时钟随报告历史及有限维先验弱收敛而在紧时段收敛。尾档用 $\mathbb E_{\pi_i}e_j\le C_R 2^{-j}$、$y_j$ 有界，额外真实档同样趋零。第二式只用 $e_j\le1$、鞅增量平方的期望相加及 (3)。

取 $0<\delta\ll1$，令 $m$ 为满足 $u_m\le c_1\log(1/\delta)$ 的最大整数，$c_1$ 足够小。则
$$
    \frac{\#\{i\in D:\sum_{j>m}C_i[j]\le H\}}{|D|}
                     \le C(\sqrt\delta+\delta H),\qquad H\ge0.       \tag{7}
$$
这是把 $C\delta^{-1/2}+H$ 代进 (6)。且除去每行普通桥概率至多 $C\exp(-c(\log(1/\delta))^{\kappa/(1+\kappa)})$ 的历史，已有
$$
             v_i(u_m)\ge c(\log(1/\delta))^{1/(1+\kappa)}.           \tag{8}
$$
用 (4) 取 $a=s^\kappa$ 即得。不用 W。(7) 是关于期望费用的行计数，(8) 是关于真实进度的概率估计。**不能**据此把 (7) 的期望也限制到 (8) 的好历史。另见[小振幅障碍](selection.md)，在 $q\to0$ 时只对逐行二次型改善选时费用，并不能解决原问题。

# 固定大正物理质量下的贯穿磁通

**研究推导，待复核。** 固定 GG 的 $\kappa,d,e$ 和[原配平中心](period.md)。在该中心上加 $t\epsilon^2\sum_x\rho_x^2/2$，保留所有闭整数面扇区。$K\in\mathbb Z^3$ 是[三个单位磁通周期](winding.md)，
$z_k=\mathbb P(K=k)/\mathbb P(K=0)$。
取
$$
   a=d5^{-h},\quad g=e\sqrt a,\quad
   t_h=2Be^2/a,\quad N>h,\quad s=5^{N-h},\quad
   \epsilon=a/s,\quad g_N=e\sqrt\epsilon,\quad
   n=sL,\qquad g_N^2 n=g^2L .
$$
$n$ 为细格边长，$L$ 为停止高度的格边长。按[正活动积分的选数](../current/patch.md#结论)，先取 $B$ 充分大、再取 $K'$ 充分大，最后取 $h$ 充分大。$t_h$ 随后固定，**不随最细层 $N$ 发散**。每层先按共同容许的边长令 $L\to\infty$。

## 结论

有 $C$ 不依赖 $B$ 且 $\varepsilon_{B,h}\to0$ 于 $h\to\infty$，使
$$
 \boxed{\quad
     1\le \liminf_n
          \frac{-g_N^2n\log z_{e_{ij}}(t)}{2\pi^2}
      \le \limsup_n
          \frac{-g_N^2n\log z_{e_{ij}}(t)}{2\pi^2}
                      \le1+C/B+\varepsilon_{B,h}
                 \qquad(t\ge t_h,\ N>h).
        \quad}                                                      \tag{1}
$$
$e_{ij}$ 为单位周期。允许原有限体积配平或固定层冻结值。对任意 $\eta>0$，对每个 $N>h$ 的充分大容许环面，**所有** $k$ 同时有
$$
    \exp\!\left[-(1+C/B+\varepsilon_{B,h}+\eta)
                  \frac{2\pi^2 |k|^2}{g_N^2 n}\right]
        \ \le\ z_k(t)\ \le\
                  \exp\!\left[-\frac{2\pi^2 |k|^2}{g_N^2 n}\right].
                                                                    \tag{2}
$$
$\varepsilon_{B,h}$ 可取非负。特别 (1) 给定层先热力学、再去格距时的**有限物理质量**上界，改进[闭游走的裸质量上界](twist.md#结论)。这与[局部磁通的低频估计](../current/patch.md)涉及不同的极限。周期估计没有用原点处的局部谱延拓取代有限环面零模。

## 角切口的对称差

只在 $t=t_h$ 证明。用[零周期分解](zero.md)和[圆周键平移](seam.md)，沿用 $\mathcal E_L$、$\beta=2\pi/L^2$、$J$ 和 $V$。条件密度中各受影响角切口的负对数和记为 $C_{\rm cut}$。对 $U\mapsto UV^{\pm1}$ 的改变量仍记 $\Delta_\pm$。在 $\mathcal E_L$ 上，
$$
 \limsup_{L\to\infty}
     \frac{\mathbb E^{(0)}\mathbf1_{\mathcal E_L}
                     |\Delta_+ C_{\rm cut}+\Delta_- C_{\rm cut}|}
          {L^3\beta^2}
                   \le C_m g^m\qquad (m>0).                         \tag{3}
$$
确实对每个主面角把两端按实数 $\phi_p\pm\beta J_p$ 读取。只在单个切口的自变量中取 Taylor。$|J|$ 的各阶矩由[压平矩 (2)](seam.md#非周期站表的压平)控制。在 $\mathcal E_L$ 上的确定界为 $C_h(1+\log L)^2$。切口自变量全程离边缘至少 $\tfrac12(\log L)^{-2}$，由[平坦切口](zero.md#平坦切口)前三阶导数只有对数幂损失。逐面与每块的三阶余项之和为
$O_h(L^3\beta^3(1+\log L)^C)=o_h(L^3\beta^2)$，
这里下标表示固定 $h$ 后送 $L$。

二阶项中，逐面自变量斜率为 $J_p/(g\ell^3)$，二阶导为零。曲率块自变量为 $\sum_{p^-\in D'}\phi_p^2/(S_X g^2 |D'|)$，一、二阶导分别为
$$
 \frac{2\sum_{p^-\in D'}\phi_p J_p}{S_X g^2|D'|},
          \qquad \frac{2\sum_{p^-\in D'}J_p^2}{S_X g^2|D'|}.
$$
因 $|\phi_p|\le\pi$，其固定阶矩至多损失 $g^{-1}$ 的固定幂。与 $\log\chi$ 的一、二阶导数用 Cauchy–Schwarz，按[零周期切口估计 (5)](zero.md#平坦切口)，每枚期望至多 $C_mg^m$。总数至多 $C L^3$，得 (3)。估计先在原标记律取期望，没有在给定任一特定孔表时删除切口。

## 两个端值的变分比较

在[正活动积分](../guard/hole.md#结论)中固定离散表、保留数据及外围。加入团相位再积分全部活动标量和相位，得到[键的真实密度 (4)](../current/patch.md#冻结的标量与可变的键)。相对于可变键的 Haar 测度，负对数依赖这些键的全部部分为
$$
                            G+C_{\rm cut},\qquad G=\Psi_{\rm eff}.
$$
零周期是按终点键另读的[三个截面和 (4)](zero.md#条件积分中周期的位置)。在 $\mathcal E_L$ 上正负两次映射分别进入正负单位周期。外围、积分域、保留因子均不变，且固定离散表后分别是 Haar 平移。由单射及正性，
$$
       z_{\pm e_{ij}}
          \ \ge\
          \mathbb E^{(0)}\mathbf1_{\mathcal E_L}
                             e^{-\Delta_\pm(G+C_{\rm cut})}.
$$
这里在整个增广空间逐表作不等式，分子只使用目标周期内的一部分积分。两周期的配分相等。相加除以二，用 $e^{-x}\ge1-x$ 得
$$
    1-z_{e_{ij}}\le
         \Pr^{(0)}(\mathcal E_L^c)
           +\tfrac12\mathbb E^{(0)}\mathbf1_{\mathcal E_L}
                         (\Delta_++\Delta_-)(G+C_{\rm cut}).
$$
由[稀有表估计 (1)](seam.md#去掉两类稀有配置)、[最低频率公式 (1)](harmonic.md#结论)及 (3)，
$$
   \limsup_L \frac{g^2L}{2\pi^2}(1-z_{e_{ij}})
                  \le 1+C/B+o_h(1),
$$
因为 $\tfrac12\beta^2L^3/g^2=2\pi^2/(g^2 L)$。在每个固定 $h,N$ 下 $1-z_{e_{ij}}=O_{h,N}(1/L)$，所以左侧可换成负对数。至此先在所用大正质量加上允许的趋零中心误差得到上界。用[逐站质量序与谐和界](winding.md#有限格结论)扩至所有更大 $t$ 得 (1)，再用同页幂界得 (2)。

## 后果和量词

在共用[指数区的环面列](thread.md#结论)上定义该页两阈值和[恒源平台阈值](bias.md#两相的比较范围)。可取一份固定 $h_0$ 和有限 $t_0=2Be^2/a_{h_0}$，使所有 $N>h_0$ 上
$$
 \begin{aligned}
    &t_{N,{\rm H}}\le t_{{\rm line},N}\le t_{{\rm spread},N}\le t_0,\\
    &t_{N,{\rm H}}\le t_{{\rm M},N}\le t_{{\rm spread},N}.
 \end{aligned}
$$
这里各层边长类可取原参考和本构造所需的共同倍数。$t_{N,{\rm H}}$ 按[校准极限](calibration.md)有有限极限。于是三个阈值均在有界物理质量范围内，裸质量平方均为 $d_{*,N}+O_{\kappa,d,e}(\epsilon^2)$。目前没有证明它们相等或各自唯一收敛。

对实常向量 $H$，按[恒磁源压强](bias.md#结论)的存在性和 (2) 直接得
$$
     \frac{e^2 |H|^2}{8\pi^2(1+C/B+\varepsilon_{B,h})}
        \le\epsilon^{-3}p_{N,t}(\epsilon H)
        \le\frac{e^2 |H|^2}{8\pi^2}
                          \qquad (t\ge t_h,\ N>h).
$$
这条定层压强不限于额外的整除条件。由[离散高斯权之比较](twist.md#结论)，$2\pi K/(g_N\sqrt n)$ 的联合律及各阶矩在先热力学、再去格距、最后 $t\to+\infty$ 的顺序下趋于三个独立标准高斯。具体给定任意精度，先选 $B$ 大，再取固定 $h$ 大，误差界就同时用于其后所有 $N>h$ 和 $t\ge t_h$。这里对周期只取共同容许边长，内两次极限可用上、下极限或任意聚点。尚未认定每个固定有限 $t$ 上的三周期极限本身就是高斯。

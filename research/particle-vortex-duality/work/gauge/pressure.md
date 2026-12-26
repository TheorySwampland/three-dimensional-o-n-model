# 只积分细层得到任意正质量位移的压强上界

**研究推导，待复核。** 取[GG 中心反项](../diagonal/period.md#结论)以及[质量稳定区间预留的局部上界](../diagonal/stability.md#留出固定质量区间)。固定 $\kappa>0$、充分小的 $d$ 及充分小的物理电荷 $e=e^{-\ell}/\sqrt d$。以下 $h$ 为源码高度，$0$ 最粗，$N$ 最细，
$$
    a_h=d5^{-h},\quad g_h=e\sqrt{a_h},\quad l_h=-\log g_h,\qquad
    V_h=(M5^h)^3,\quad \epsilon=a_N,\quad g=g_N,\quad
    V_{\rm phys}=d^3 M^3 .
$$
有限环面先用原中心 $d_*(N,n)=2g^2\mu_*$，$n=5^N M$。真实格点作用再加 $\tfrac12t\epsilon^2\sum_x\rho_x^2$，相应配分为 $Z(t)$。各步使用[有符号历史和正条件概率](../diagonal/history.md#保留一步读数)中保留的参数和结论。有关冻结反项、极限与局部窗的结论见[全轴热场](thermal.md)。

## 结论

记 $p(t)=V_{\rm phys}^{-1}\log Z(t)$。对每个 $T\ge1$，所有充分细的层和每层充分大的容许环面，有
$$
 \boxed{\quad
   0\le p(t)-p(0)-t p'(0)\le C_{\kappa,d,e} (1+T)^3,\qquad
                            0\le t\le T .
 \quad}                                                            \tag{1}
$$
只用早停的细层处理任意正质量变化，原最粗层的分量估计用于 $t=0$ 和一个固定的小负参照点。尤其没有假定 $t>4\kappa$ 后仍有 Higgs 真空展开。[二次型改进](quadratic.md)进一步给全实轴的 $Ct^2$ 界。

## 选一个共同的停止高度

取整数 $i\ge2$，$b=a_i$，使
$$
                 (T+1)b/(2e^2)\le c_*,\qquad
                    b^{-1}\le C_{d,e}(1+T)                         \tag{2}
$$
其中 $c_*$ 是[局部稳定性](../diagonal/stability.md#留出固定质量区间)的充分小常数，缩小一次后固定。令 $N>i$。改变量
$$
               \mu_t=\mu_*+t\epsilon/(2e^2)
$$
在前 $N-i$ 步有 $5^{N-i}|\mu_t-\mu_*|\le c_*$。由[高度平移](restriction.md#无去除区的递推逐步相同)，原输入的无移除轨道在这些步保持，故对 $|t|\le T$，应用[质量方向的递推](../diagonal/stability.md#线性部分和余项的传递)得到两份共同的 `Good.flow` 界。此处只需 `Good`，不需在 $b$ 处重新选择 Higgs 末层的小量。域、速率、局部常数和 $K,c_R$ 都不随 $i$ 增大而改变。

需使同一个原始活动积分在两组高度编号下都能应用[带移除区的逐层定理](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperRegSum.lean#L15-L19)，以下给几何细节。

* 在原模型选[标准半径](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperGoodProof.lean#L19-L25)
  $r_h=25\lceil(7/5)K l_{\max(h,1)}/25\rceil$，只将 $r_i$ 改为 $r_{i+1}$。仍有 $K l_h\le r_h\le2K l_h$（$h\ge1$）、单调性与 $r_0=r_1$。用新半径按[铺分存在性](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperPavF.lean#L21-L29)重选第 $i-1$ 步的铺分，中心半径按 $r_{h+1}/10-6$ 取。该步额外要求 $2(r_i+25)/5^i+2\le r_1$，由 $i\ge2$ 及上述线性增长即得。其余边长条件在每个 $N$ 按需取大 $M$ 即可。原[选反项](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperGoodProof.lean#L195-L230)不读铺分或这些半径，故原中心保持不变。所有原最粗层估计用于满足[完整 Good 条件](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperAdmF.lean#L55-L84)的这套几何。
* 现在令 $M'=5^iM,N'=N-i$，新高度 $h'$ 对应 $h=h'+i$，以 $b,l_i$ 为新末层参数，继承所有 $h\ge i$ 的铺分、核和中心半径。新 $r'_0=r'_1$ 正由上项安排。铺分在新单位格上的投影直径满足 $2(r_{i+h'+1}+25)/5^{h'+1}+2\le r_{i+1}$，这是[原半径的计算](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperGoodProof.lean#L159-L171)在 $l_i$ 的版本。故可用同一铺分和邻接关系，按新直径参数填入[几何](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperStrc.lean#L181-L205)。预留盒任取单点，本页没有标记。`Good` 中所有数值门槛在 $i$ 增大时保持或改善，两份无移除轨道已由 (2) 控制。
* 对原无标记族先取联合结构，保留高度 $h\ge i$ 的全部三元表，去掉最粗失败标签。按[结构及移除集的递推](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperStrc.lean#L142-L173)，这给新编号的合法结构，因两者从最细空移除集开始，同一三元表用同一铺分逐步产生同样的 $R_h=\mathrm{RR}_h,H_h=\mathrm{HO}_h$。用[结构双射](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperStrcProof.lean#L875-L882)按新几何重新分解。分量可以改变，联合的 $R_h,H_h$ 不变。[深区、外层](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperPavF.lean#L33-L44)也只读联合结构。
* 给定原历史的保留数据及高度 $i$ 上实际构形 $y_i$，它满足[实际窗口中的可容许性](../diagonal/history.md#全部窗口内的小参考场)。以无开关、单点参数系统读[`Adm`](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperAdmF.lean#L134-L179)。前两项自动，第三项的半径、深区、参考场及尺度都相同，第四项的 `OKw` 由联合结构和未移心的 `cn` 递推，也完全相同。故 $y_i$ 在新编号亦可容许。[未移心活动积分 `GG`](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperRegF.lean#L140-L150)同样只读上述数据，数值逐项相等。后面作两份质量的比较时，两边都用**重分解后的同一族**，因而不必假设旧、新分量的移心量相等。

## 活动积分的商

令 $\mathcal G_t(y_i)$ 为上述高层活动积分在输入 $\mu_t$ 的值。历史和保留数据暂不写出。记
$$
   D(t)=- (\mu_t-\mu_*)\epsilon^2 V_N
             -\sum_{h=i}^{N-1}\sum_{q\text{ 在高度 }h}
                          (v_{h,q}(t)-v_{h,q}(0)),                 \tag{3}
$$
其中 $v_{h,q}$ 是无移除区的[真空步常数 `vS`](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperRegF.lean#L43-L51)。和取全部站点，不随历史改变。对 $0\le t\le T$，
$$
    \log\!\left(e^{-(\mu_t-\mu_*)\epsilon^2 V_N}
                   \frac{\mathcal G_t(y_i)}{\mathcal G_0(y_i)}\right)
       \le D(t)+C V_i+
              C\sum_{h=i}^{N-1}(|H_h|+|R_h|).
\tag{4}
$$

**证明。** 两份输入仅在 $h\ge i$ 上使用[`IndC0` 的指数恒等式与 `IndC1` 的局部界](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperAdmF.lean#L198-L228)。由[每步的实际函数](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperRegF.lean#L87-L139)，移心只用无孔的经典能量与核，故与 $\mu$ 无关，`mS` 同样无关。按[塔上展开](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperThCG.lean#L34-L37)把 `tS` 展回取出层，两边的全部经典能量精确消去。

1. 活动积分中 $v_{h,q}$ 只对 $q\notin R_h$ 求和。每项有共同常数界，由[一步局部界及真空数据](../diagonal/stability.md#一步对相互作用的微分)。补回其余项只付 $C\sum |R_h|$。
2. 高度 $i$ 的 `WS` 在 $R_i$ 外逐站至多 $K$。其余从 `tS` 展开的 `WS` 在高度 $j$、$i<j<N$ 只在 $H_{j-1}\setminus R_j$ 求和，各项同样至多 $K$。确实[几何距离 (b)](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperPavF.lean#L46-L54)给远离深区的条件，原窗口上从 $y_i$ 继续取零涨落的塔满足 `Adm`。也可直接在新几何中用[单步可容许性](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperAdmProof.lean#L3711-L3794)递推，因为 $y_i$ 的 `RefU` 也由前节的相同半径传递。
3. 最细高度 $N$ 不对保留站点声称 `WS` 有界。按[`topF`](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperRegF.lean#L60-L71)，每个这样的站点在对数商中给
   $$
        -(\mu_t-\mu_*)\big(g^2\rho_x^2-\epsilon^2\big)
                               \le(\mu_t-\mu_*)\epsilon^2 .
   $$
   这正是本节使用 $t\ge0$ 之处。由 (2) 右侧一致有界。

三项相加得 (4)。所需界的常数与 $i$ 无关。

## 在原历史上积分

按[无标记历史的构造](../diagonal/history.md#保留一步读数)，保留到 $y_i$ 的所有真实窗口变量。条件于这些变量，真格位移 $e^{-t\epsilon^2\sum \rho_x^2/2}$ 的平均恰是 (4) 中对数内的量。具体地无标记时 $R_N=\varnothing$，全体最细站点的模长项均在 `GG` 的最细初值中，包括 $H_{N-1}$ 上已经固定的变量。[原区域因子](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperModG.lean#L166-L199)在最细层另读的只有整数曲率修正与约束，没有第二份模长权。位移非负且至多一，原换元积分可以直接带入这一可测因子。初值使用 $g^2\rho^2-\epsilon^2$，故 (4) 中显式的常量因子恰好补齐真格位移。

由[历史总绝对权](../diagonal/history.md#保留区与有符号权重的总量)，
$$
       Z^{-1}\sum_\sigma
           e^{\mathrm{costF}(\sigma)}\int |w_\sigma|
                               \le e^{C V_0}.
$$
这里 $Z=\sum_\sigma\int w_\sigma$ 取原中心的历史归一。[成本的定义](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperThCG.lean#L75-L80)包含 $\sum_{h<N} l_{h+1}(|H_h|+|R_{h+1}|)$。故在 (2) 另将 $i$ 的下端取为充分大的固定值，$C\sum_{h\ge i}(|H_h|+|R_h|)$ 可由一份成本加 $C V_i$ 支付。对原中心末层的有符号权先取模，对正的条件概率用 (4) 后积分，得到
$$
                  \log\frac{Z(t)}{Z(0)}\le D(t)+C V_i .
\tag{5}
$$
这里左边 $Z(t)$ 是真实配分，原模型到历史展开的共同常数已经相消。

## 去掉共同的线性项

对 $|t|\le T$，有
$$
                |D(t)-tD'(0)|\le C V_i .
\tag{6}
$$
具体地，令 $L=5^{N-i},L_j=5^j,q=L_j/L,E_b=e\sqrt b$，重标参数 $s=tb/(2e^2)$。无移除区的 $v$ 总和取负号后恰为[真空带窗积分的对数](../diagonal/pressure.md#分解配分)中除末层外的全部步，加与质量无关的常数。使用[带窗二次界](../diagonal/pressure.md#带窗实积分的统一二次界)及[步间求和](../diagonal/pressure.md#求和)的内部步骤，$0\le j<N-i$。这些步骤的 Hessian 正下界来自内部软钉，独立于终点 $b$。为看出常数，令 $r=E_b\sqrt q,\ x=bq,\ P=K^2(-\log r)^8$。逐步关于 $s$ 的二阶导绝对值至多
$$
                C V_i q^{-3}q^2
                      \big(r^3 P^3+r^4+x^2r^2\big).
$$
第一项来自输入的二差，第二、三项来自方差，使用真空一阶方向界及凸域的二次余项界即可。不用末层的模长方向本征值。除以 $V_i$ 后各项在 $q$ 的几何级比上统一可和，因为 $E_b^3(1+|\log E_b|)^{24}$ 一致有界。有限体积导数也可用二差除以步长平方后趋零得到。由 (2) 中 $s$ 一致有界，即得 (6)。

取一个固定 $\tau>0$，使 $-\tau$ 在原有的[小质量稳定区间](../diagonal/stability.md#结论)内且 $\tau\le1$。有
$$
               \log\frac{Z(-\tau)}{Z(0)}=D(-\tau)+O_{\kappa,d,e}(V_i).
\tag{7}
$$
这一步用[原末层压强公式 (2)](../diagonal/pressure.md#分解配分)于两份参数。核和归一常数相同，唯一的显式质量仿射项是[真空常数 `q0F`](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperExpG.lean#L65-L77)中 $-\mu\epsilon^2 V_N$ 对对数配分的贡献。$h\ge i$ 的差值正是 (3) 中的其余部分。$h<i$ 的各步真空差每站有界，最粗积分之差亦为 $O_{\kappa,d,e}(V_0)$，故总余项至多 $C V_i$。

用 (7) 识别斜率时，若再乘 $T$ 会多失一个幂。为避免此损失，对固定 $\tau$ 保留每步的一阶差。由[无孔轨道差及一步微分](../diagonal/stability.md#一步对相互作用的微分)，$0\le h<i$ 的每站真空差至多
$C_{\kappa,d,e}5^{-h}$，因为轨道差至多 $C5^{N-h}\tau\epsilon/e^2$，再乘有界的单步微分常数。因此 (7) 的误差可取 $C V_i5^{-i}$。而 (6) 在 $-\tau$ 处有额外的 $O_{\kappa,d,e}(5^{-2i})$ 因子，由 $s^2$ 得到。压强凸性遂给
$$
       V_{\rm phys} p'(0)\ge D'(0)- C_{\kappa,d,e}V_i5^{-i}.
$$
代入 (5)–(6)，用 $T5^{-i}\le C_{d,e}$ 与 $V_i/V_{\rm phys}=b^{-3}$ 得 (1)。整个证明只将最细到高度 $i$ 的活动积分在质量偏移后重新计算。它没有在新末层使用需要 $b$ 相对 $E_b$ 足够大的定理。

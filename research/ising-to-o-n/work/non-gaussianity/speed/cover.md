# 首次穿越所需的小盒数

**研究稿，待复核。** 用[普通桥的穿越低尾](crossing.md)的三维临界 XY、端点 $a,b$、层带 $S$ 和半径 $R$，并假设该文 (1)。给定二进数 $s\le c'R/256$，要求 $A=s^{o(1)}$。用边长 $s$ 的半开格盒划分全格，格网原点可任取。记 $J_s$ 为从 $a$ 到首次抵达层带远边以前在 $S$ 中访问的不同格盒数。令
$$
              W=W_R,\qquad W'=W_s^{(R)}
$$
如[小盒命中 (1)](ball.md)，$C_*$ 统一取到足够大。特别有 $W\lesssim W'\lesssim A^2$。有限自由盒先穷竭，再取 $R$ 大。以下称以高概率满足带常数的界，是指给定任意 $\epsilon>0$，可取只依赖模型、固定几何、所列假设及 $\epsilon$ 的常数使失败概率的迭代上极限不超过 $\epsilon$。

## 结论

若还假设普通二点在全部尺度有某个统一下增长
$$
                X_l/X_n\le C(l/n)^\rho\qquad(1\le l\le n),\
                         \rho>0,                                    \tag{1}
$$
则以高概率有
$$
 \boxed{\qquad
 \frac{(R/s)^{3/2}}{C_\epsilon (W^3 W')^{3/2}}
           \ \le J_s\le\ C_\epsilon (W')^3 (R/s)^{3/2}.
 \qquad}                                                            \tag{2}
$$
这同时给出两个端点的量级，例如当 $W'$ 有界时首次穿越所需格盒数即为 $(R/s)^{3/2}$ 量级。即使去掉 (1)，任意固定 $0<\theta<1$ 及 $s\asymp R^\theta$ 仍有
$$
                    \frac{\log J_s}{\log(R/s)}
                              \ \longrightarrow\ 3/2                \tag{3}
$$
依概率成立。这是两种格点尺度一起变化的计数结论，没有断言路径的连续极限存在。

## 先固定端点的一格三次矩

给定 $M$ 充分大。由[六面截断](crossing.md#两种停止)，只需计 $a+Q_{\lfloor MR\rfloor}$ 内的格，概率损失至多 $C/M$。令 $F$ 为交到该盒及 $S$ 的一个格，$N_F$ 为全程在 $F$ 访问的不同点数。以下在 (1) 下证明
$$
       \limsup_{\rm box}\mathbb E_{ab}N_F^3
                \lesssim_M (s/R)^{3/2}
                                 \big(s^{3/2} W'/A\big)^3 .         \tag{4}
$$
取
$$
 \max\{1/4,(3/2-\rho)/3\}<\eta<1/2,\qquad
 V_j^{(\eta)}=\max_{0\le k\le j}2^{-\eta(j-k)}v_k,\qquad
 b(l)=l^{-3/2}V_{\lfloor\log_2 l\rfloor}^{(\eta)}.
$$
令 $j=\log_2 s,\ i=\log_2 R$。由[两根远腿的三次矩 (2)](../../large-charge/crossgap.md)，有
$$
  \limsup_{\rm box}\mathbb E_{ab} N_F^3
       \lesssim (s^3 b(s))^3
             \left[\frac{b(R)}{b(s)}+\min\{1,a_R/g(3s)\}\right].
                                                                    \tag{5}
$$
说明其固定端点及计数版本。这里每格到两端都有至少 $4s$ 的距离，不需处理含端点的格。对格内三个互距至少 $l$ 的标记，用该文 (7) 的交换式。在对外端求和处，改用
$$
 G_{ap},G_{bp}\lesssim a_R,\qquad
 H_{qa}(p),H_{qb}(p)\lesssim b(l)a_R,\qquad
 H_{ab}(p)\lesssim b(R)a_R,
$$
其中 $p,q$ 为不同标记。这由[近腿 (1)](../../large-charge/nearleg.md)、[逐腿反射 (1)](../../large-charge/pointmirror.md)及固定倍率比较得到。每项除以 $G(a-b)\asymp a_R$ 后仍是该文 (6) 的上界。为计不同点，只须用经过次数的三阶积。对三个不同点切开并交替换色，所指派切口的三个局部阶乘因子可在输出的固定荷矩上由[有源次数矩 (5)](../../large-charge/finitebridge.md)的证明吸收。此处原始球面配对的方向读作 XY 有向配对时单位荷两种取向同权，切口的额外度数仅取决于边重数。故仍可用同一交换界。单点只计访问指示，其均值至多 $C b(R)$。按[三标记的分格](../../large-charge/crossgap.md#先对远腿求和)直接对指示之和作三次矩递推，得到 (5)。

由 (1) 的[轴值比较 (4)](../../large-charge/outerleg.md)，$g(3s)\gtrsim A_j s^{-3/2}$。有
$$
      V_i^{(\eta)}\lesssim W'/A,\qquad
      V_j^{(\eta)}\lesssim (W'/A)(A_j/A)^{1/3}.
                                                                    \tag{6}
$$
第一项因 $\eta>1/4$ 直接成立。对第二项令 $q=q_{\ell_s}^*$。当 $k\ge\ell_s$ 时用 $v_k\le C q L_k$，其中 $L_k$ 是指数 $1/4$ 的平滑量。要保留 $A_j$，还须去掉 $L_k$ 的历史尾部，以下直接用[全方向荷比 (1)](../../large-charge/directionalratio.md)，
$$
                   v_k\lesssim q\, A_k .
$$
该文右端的 $g(2^{k-2})$ 由固定倍率盒和控制。由 (1)，
$$
 A_k\lesssim\min\{A,2^{(3/2-\rho)(j-k)} A_j\}
       \lesssim A^{2/3} A_j^{1/3}2^{(3/2-\rho)(j-k)/3}.
$$
乘回权即可。$k<\ell_s$ 时用 $v_k\lesssim A$ 和 $2^{-\eta(j-k)}\le A^{-\eta C_*}$，由 $q\gtrsim A^{-2}$、$A_j\gtrsim A^{-1}$ 吸收。后两者都是[浅层下界](layer.md)及反射下界的推论。这就得到 (6)。将 (6) 代入 (5)，后一项中的 $A/A_j$ 正好抵消，得 (4)。

## 估计已用格数

在截断区域取全部候选格，共 $O_M((R/s)^3)$ 个。对其中心应用[小盒命中 (1)](ball.md)，求和并用 Markov 得 (2) 的上界，这一步不用 (1)。

在截断成功时，按[穿越低尾 (3)](crossing.md)，以高概率有
$$
       c_\epsilon R^{3/2}/(A W^3)
          \le N_S\le J_s^{2/3}
                      \left(\sum_F N_F^3\right)^{1/3}.
$$
最后对访问过的格使用 Hölder，再把三次和放大到所有候选格。由 (4)，和式以高概率至多 $C_\epsilon (R/s)^{3/2}(s^{3/2} W'/A)^3$。代入得到 (2) 的下界。

若去掉 (1)，用[有限桥 (3)](../../large-charge/finitebridge.md)的任意固定 $p\ge4$，每个格的 $p$ 次矩至多 $C_p(s^{3/2} W'/A)^p$，因为 $V_j\le C W'/A$。同一计算给出
$$
             J_s\ge c_{\epsilon,p}
               (R/s)^{3/2-3/(2(p-1))}
                        (W^3 W')^{-p/(p-1)}
$$
以高概率成立。对固定 $\theta$，$W,W'$ 都为 $R^{o(1)}$，先取任意充分大的固定 $p$，由此及前述上界得 (3)。

## 指定小盒的命中率

若除 (1) 外还满足[前缀估计 (1)](prefix.md)，即 $\sqrt{K(le_1)}\le C(R/l)^{7/4}\sqrt{K(Re_1)}$ 对 $1\le l\le R$ 成立，则对上述每个格
$$
 \liminf_{\rm box}\mathbb P_{ab}(\gamma\cap F\ne\varnothing)
       \gtrsim_M (s/R)^{3/2}\left(\frac{a_R m_R}{W'}\right)^{3/2},
 \qquad m_R=R^3\sqrt{K(Re_1)} .
$$
因为[有限桥三点](../../embedding/association/harmonic-bridge.md)给 $\mathbb E N_F\gtrsim_M s^3 m_R/R^3$，对一、三次矩应用 Hölder 并用 (4)。这里的命中针对整条桥。仅靠这个下界，不能断言首次通过以前命中每个给定格也有同样概率。

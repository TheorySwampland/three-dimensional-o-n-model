# 除可和长度外，速度上界可以保持到负二分之一次时间

**研究推导，待复核。** 三维临界自由 XY，允许任意额外物理荷。用[共同包络与上冲费用](width.md)的 $R,B$，仍以 $G_t$ 为[实际角势](../equator/step.md)。令 $E(t)=m_\infty-G_t$，总体绝对长度按 $R(t)\,dt$ 计。$R$ 恒零时无需以下论证。取任意 $\delta>0$，对大的正整数 $k$ 写
$$
       q_k=2^{-k},\qquad \lambda_k=q_k k^{1+\delta/2},
       \qquad \varepsilon_k=q_k k^{1+\delta},
       \qquad T_k=\lambda_k^{-1/2}.
$$

## 结论

存在可测集 $\mathcal A$ 满足
$$
               \int_{[t_0,\infty)\setminus\mathcal A} R(t)\,dt<\infty .
                                                                    \tag{1}
$$
若 $t\in\mathcal A$，$q_k\le B(t)\le2q_k$，则对 $|u|\le T_k$ 有
$$
 \boxed{\quad
     t\ge 2T_k,\quad R(t)\le\lambda_k,\quad
     R(t+u)\le\varepsilon_k,\quad
     B(t+u)\asymp E(t+u)\asymp q_k .
       \quad}                                                       \tag{2}
$$
时间尾只在充分晚处使用，所以可把前面任一有限段从 $\mathcal A$ 中拿走。固定间隔 $\ell>0$ 的等比轴也有同一结论，(1) 改成对不在 $\mathcal A$ 的样本求和。这里 $\mathcal A$ 可对实时间和这根轴共用。

## 删去三个集合

$R>0$ 故 $I_k=\{q_k\le B\le2q_k\}$ 是区间，两端点可全删，且 $\int_{I_k} R^2\le q_k$。以下估计允许区间为空。

* 删掉 $I_k$ 两端各 $3T_k$ 的长度及 $t<3T_k$ 的部分。由 Cauchy，所删 $R$ 积分至多 $C(q_k T_k)^{1/2}$，可和。
* 删去 $R>\lambda_k$ 的部分，费用至多 $q_k/\lambda_k$，仍可和。
* 在 $I_k$ 中看 $R>\lambda_k$ 的各连通分支。若分支内 $\sup R>\varepsilon_k$，则再把两端各加宽 $T_k$ 后删去。计费时只须看位于分支外且尚未删去的部分，$R\le\lambda_k$。

对最后一步，可先把 $I_k$ 左端改成与 $[2T_k,\infty)$ 相交后的新左端，至多两端的分支不具备双低端点，另付 $C\lambda_k T_k$ 即可。其余每个需要加宽的分支都由[上冲下界 (2)](width.md#一段的费用)消耗至少 $c\varepsilon_k^{3/2}$ 的平方积分。若没有共同常数，沿反例列用 $l\ge 2T_k$、$A/\lambda_k\ge k^{\delta/2}$ 就违反该式。因而加宽的总费用至多
$$
           C\lambda_k T_k(1+q_k\varepsilon_k^{-3/2})
                     \le C\lambda_k^{1/2}+C q_k/\lambda_k .
$$

离散轴上，任意长度为 $L$ 的区间至多有 $1+L/\ell$ 个样本。且在 $I_k$ 内的样本有
$$
                 \sum R(t_i)^2\le C_\ell q_k .
$$
这是因为 $R$ 在长度 $\ell$ 内两侧可比，而从 $I_k$ 左端至无穷的积分至多 $2q_k$。向右给每一枚样本配长度 $\ell$ 即可。故三项计费均保持，边界的零长度区间也允许。取剩余部分为 $\mathcal A$，即有 (1) 和 (2) 的前三项。

在所留的每个窗中，按第一项删选有 $B(t+u)\asymp q_k$。由[两种包络 (1)](width.md#可以共用的一份包络)，$\int_{t+u}^{\infty}H_\nu^2\asymp q_k$，因 $R(t+u)^2\log^2(e/R(t+u))=o(q_k)$。再用[整轴亏损 (1)](../equator/deficit.md#整轴及单次访问)即得 $E(t+u)\asymp q_k$。相应的时间尾比 $q_k$ 的任意固定幂小。实际上由[实际一步 (5)](../equator/step.md#真实的一步)还有
$$
       |G_{t+u}-G_t|\le C(1+T_k)\varepsilon_k^2+o(q_k^2)=o(q_k).
                                                                    \tag{3}
$$
这里用同一整轴的原格截断，实时间的两个零头均可用不足一步的上盖。

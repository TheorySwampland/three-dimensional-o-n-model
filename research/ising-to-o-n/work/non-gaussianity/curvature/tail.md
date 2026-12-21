# 对整条真实报告历史的协方差上尾

用[似然幂界](renyi.md)的全部记号和增长前提。令 $Y_s=sU+W_s$ 为连续报告，$W$ 是独立标准实布朗运动，$\mathcal F_s$ 为报告历史。记
$$
       C_s=\operatorname{Cov}(U\mid\mathcal F_s),\qquad
       m_s=\mathbb E[U\mid\mathcal F_s],\qquad
       L_R(T)=T^{5/2}+T^2\log(2R).
$$
固定时刻的后验只用 $Y_s$，故当 $s=tX_R$ 时 $s C_s$ 与原始自旋表 $S$ 的 $t\operatorname{Cov}(S\mid\sqrt t\,S+Z)$ 同律。

## 历史极大值

有常数 $c,C>0$，对 $1\le T\le cR$ 和 $x\ge0$，
$$
 \boxed{\quad
    \Pr\left\{\sup_{0\le s\le T}
        T(\|C_s\|_{\rm op}+\|m_s\|^2)>C(L_R(T)+T x)\right\}
                      \le 2e^{-x}.
       \quad}                                                       \tag{1}
$$
这里不要求磁场极限高斯，概率由原模型和独立噪声生成。结论不限制任意指定外场。

给定 $\mathcal F_s$，考虑另一份未使用的报告 $\sqrt T U+Z'$，令 $D_s$ 为其条件分布相对于标准高斯的相对熵。由高斯最大熵，以 $B=T C_s$ 记，
$$
  2D_s\ge T\|m_s\|^2+\operatorname{tr}\big(B-\log(I+B)\big)
      \ge T\|m_s\|^2+\tfrac12 T\|C_s\|_{\rm op}-1 .                  \tag{2}
$$
右侧保留最大特征值，利用 $r-\log(1+r)\ge r/2-1$。

记 $F_s$ 为历史至 $s$ 相对纯布朗运动的似然。对有界输入，
$$
   F_s=\mathbb E_{U'}\exp\left(U'\cdot Y_s-\tfrac s2\|U'\|^2\right),
$$
$U'$ 为独立先验。把未使用的一份报告取作 $s$ 后长度 $T$ 的增量除以 $\sqrt T$。则
$$
             D_s=\mathbb E[\log F_{s+T}\mid\mathcal F_s]-\log F_s .
$$
因为未来增量的布朗桥不含额外信号。真实报告下 $1/F_s$ 为鞅，$\log F_s$ 为次鞅。因此
$$
           D_s\le \mathbb E[\log F_{2T}\mid\mathcal F_s]-\log F_s .
$$
对 $\alpha=c_1/(2T)$ 使用条件 Jensen 和正鞅极大不等式。由[似然幂界 (2)](renyi.md)可取 $c_1$ 使
$$
    \mathbb E F_{2T}^\alpha\le e^{C\alpha L_R(T)}.
$$
故除去概率至多 $e^{-x}$，所有 $s\le T$ 有 $\mathbb E[\log F_{2T}\mid\mathcal F_s]\le C L_R(T)+x/\alpha$。再对 $1/F_s$ 用极大不等式，除去另一个 $e^{-x}$ 后 $-\log F_s\le x$ 同时成立。只在有理时刻取交即可，因为 (2) 的右侧是连续过程。得到 (1)。

## 固定阈值的必要概率

再取[磁窗附近的正曲率检验](../speed/curvature.md)的全部前提，含高斯极限与非线性预测差。特别地
$$
 A_R=2+\max_{r\le R} X_r/r^{3/2},\qquad
 \Gamma_R=A_R^4\log^{3/2}(2+R).
$$
设 $H\to\infty$，$H\le cR$，并取固定 $\kappa>1$ 满足
$$
                   H^\kappa(\Gamma_R/H)^{4/3}\longrightarrow0 .     \tag{3}
$$
则存在充分慢的 $T_R\to\infty$ 和确定的 $s_R\in[T_R,H]$，使
$$
 \boxed{\quad
       \Pr\{s_R\|C_{s_R}\|_{\rm op}>\kappa\}
                     \ge c_\kappa H^{-\kappa-5/2}.
       \quad}                                                       \tag{4}
$$
在 (3) 下 $\log R\lesssim H^{1/6}$，故 (1) 的 $L_R(H)=O(H^{5/2})$。当 $\log\Gamma_R=o(\log H)$，可对角取 $\kappa\uparrow4/3$，得到阈值 $4/3-o(1)$，确定时刻事件概率至少 $H^{-23/6-o(1)}$。固定阈值时上界取 $H=R^{o(1)}$ 或足够大的固定对数幂均可，只须满足 (3)。还可在事件中要求
$\|Y_{s_R}/\sqrt X\|_\infty\le C\sqrt{(s_R/X)\log R}$，只将概率下界减半。这是原始自旋的真实外场，用噪声高斯尾即可。

证明中采用[较弱精度厚壳 (1)](../speed/curvature.md)，原始精度取 $H/X$。由该文两端估计，有 $|V|\le B_0$，令 $F(s)=\mathbb E\operatorname{Var}(V\mid\mathcal F_s)$，有
$$
               F(T_R)\ge c_0,\qquad F(H)\le C(\Gamma_R/H)^{4/3}.
$$
把 $T_R$ 降得足够慢可取 $T_R<H$。记 $P(s)=\Pr(s\|C_s\|_{\rm op}>\kappa)$。由[方差损失率](../posterior/hazard.md#同一个停止公式)，
$$
       -s F'(s)
          \le\kappa F(s)
             +B_0^2\mathbb E[s\|C_s\|_{\rm op}\,;\ s\|C_s\|_{\rm op}>\kappa]
          \le\kappa F(s)+C H^{5/2}P(s)+O(H^{-10})
$$
在 $T_R\le s\le H$ 上成立。末步用 (1)，先取 $x=20\log H$ 再积分其上尾。乘 $s^\kappa$ 对 $d\log s$ 积分，得到
$$
       c_0 T_R^\kappa\le H^\kappa F(H)
                       + C H^{5/2}\int_{T_R}^H s^\kappa P(s)\frac{ds}{s}
                       +o(1).
$$
结合 (3) 即得 (4)。还得到该加权积分至少为 $c T_R^\kappa H^{-5/2}$。若允许时刻依赖历史，直接由[同一停止公式](../posterior/hazard.md)及这两个端点可把 (4) 的事件换为 $\sup_{T_R\le s\le H}s\|C_s\|>\kappa$，概率下界为 $c(T_R/H)^\kappa$。两类结论的区别在于是否预先指定时刻。

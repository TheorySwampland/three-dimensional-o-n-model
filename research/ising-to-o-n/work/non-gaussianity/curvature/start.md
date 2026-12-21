# 薄区低端的整条历史有小的后验误差

取[薄区估计](thin.md)的几何与单尺度增长，不用高斯极限。令 $D$ 为该薄区，$U_D$ 是 $D$ 中原始两实分量自旋表除以 $\sqrt X$，$A=\operatorname{Cov}(U_D)$。取 $Y_s=s U_D+W_s$，$W$ 为独立标准布朗运动。记条件均值和协方差为 $m_s,C_s$。线性预测的两项为
$$
                  H_s=A(I+sA)^{-1},\qquad M_s=H_s Y_s .
$$
有常数 $c,C$，当整数 $p\ge2$、$T>0$、$pT\sqrt v\le c$、$0<\eta\le1$ 时，
$$
 \boxed{\quad
 \Pr\left\{\sup_{s\le T}
        \left(T\|C_s-H_s\|_{\rm HS}+
                    \sqrt T\|m_s-M_s\|\right)>\eta\right\}
                  \le (C v^{1/5}/\eta)^p.
          \quad}                                                     \tag{1}
$$
特别地 $\|A\|\le C v$，故当 $v\to0$ 时，在任意 $T\le c_p/\sqrt v$ 上，$\sup_{s\le T}s\|C_s\|$ 超过一的概率可按 $p$ 取得任意固定幂的上界。$p$ 越大时 $c_p$ 越小。在 $T\le v^{-1/2+\epsilon}$ 上可取 $p\asymp v^{-\epsilon}$。这是[变薄的观测区](strip.md)正曲率必须出现以前的一个上界，尚未延伸到 $T\asymp v^{-1}$。

## 低精度的高次范数

令 $\mathbb Q$ 为先验换成实高斯 $\mathcal N(0,A)$ 时的报告律，$\mathbb P$ 为原报告律。在时刻 $2T$ 的历史上记 $f=d\mathbb P/d\mathbb Q$。端点充分，故 $f$ 是 $Y_{2T}$ 的函数。断言
$$
                          \|f-1\|_{L^p(\mathbb Q)}\le C v^{1/5}.
                                                                    \tag{2}
$$
先对白化后的端点按[匹配高斯的 Hermite 展开](../mirror/noise.md#正交展开)。次数 $n>0$ 的分量为 $f_n$。沿用[薄区的平方和证明](thin.md#带单根的平方和)，去掉独立窗端。只有 $n=2m$、两号各 $m$ 个时非零，且 $n=2$ 时 Wick 扣除后为零。当 $n\ge4$ 时，两份匹配合成的图只有重边和长圈。第一份最短边被第二份排除，所以 $j$ 个重边以外至少还剩四个点。由该文对长圈与截断核的估计，报告张量的平方积分至多
$$
      C^n(m!)^2 \max_{j\le m-2} v^{j+3(n-2j)/5}
                            \le C^n(m!)^2 v^{n/2+2/5}.
$$
白化不增加范数，故 $\|f_n\|_2^2\le(C T\sqrt v)^n v^{2/5}$。

为说明高次矩与维数无关，把 $f_n$ 看作标准实高斯上的对称 Wick 张量 $B$ 的收缩，$\|f_n\|_2^2=n!\|B\|_{\rm HS}^2$。这可行是因为实和复的第 $n$ 阶 Hermite 空间相同。取大于等于 $p$ 的最小偶数 $2k$，将 $2k$ 份 Wick 词相乘取期望，则每个配对只连不同份。逐个配对指标使用 Cauchy–Schwarz，每个指标恰在两份张量中各出现一次，故每一项绝对值至多 $\|B\|_{\rm HS}^{2k}$。配对个数至多 $(2kn)^{kn}$。用 $n!\ge(n/e)^n$ 得 $\|f_n\|_p\le(Cp)^{n/2}\|f_n\|_2$。按次数求和给 (2)，因为 $pT\sqrt v$ 充分小。

## 历史上的条件比较

以 $\mathcal F_s$ 为报告历史。置
$$
         e_s=\mathbb E_{\mathbb Q}[(f-1)^2\mid\mathcal F_s],
         \qquad r_s=\mathbb E_{\mathbb Q}[f\mid\mathcal F_s] .
$$
当 $e_s\le1/4$ 时，$r_s\ge1/2$，且从当前到终点的记录的两种条件律有密度比 $f/r_s$，与一的条件二范数距离至多 $2\sqrt{e_s}$。

取下一段时长 $T$ 的增量除以 $\sqrt T$。给定 $\mathcal F_s$，在 $\mathbb Q$ 下该向量是高斯，均值 $\sqrt T M_s$，协方差 $I+T H_s$ 的算子范数一致有界，因为按[薄区的核行和](thin.md#未重复的部分)有 $\|A\|\le C v$。在 $\mathbb P$ 下其均值为 $\sqrt T m_s$，协方差为 $I+T C_s$。按条件 Cauchy–Schwarz，用任意单位向量测试中心化的一阶矩，再用任意 Hilbert–Schmidt 范数一的实对称矩阵测试关于高斯均值的二次型。高斯下两者的方差至多为常数，后者由 Wick 公式给出。减去均值差外积后得到
$$
               T\|C_s-H_s\|_{\rm HS}
                    +\sqrt T\|m_s-M_s\|\le C\sqrt{e_s}.
$$
右侧过大事件由正鞅
$\mathbb E_{\mathbb Q}[|f-1|^p\mid\mathcal F_s]\ge e_s^{p/2}$
的极大不等式控制，先在 $[0,T]$ 的有理时刻使用，再用后验参数连续性。具体地，令 $\mathcal B$ 表示某个所用时刻有 $e_s>c'\eta^2$，则
$$
  \mathbb Q(\mathcal B)\le
       \|f-1\|_p^p/(c'\eta^2)^{p/2},\qquad
  \mathbb P(\mathcal B)\le\mathbb Q(\mathcal B)
                  +\|f-1\|_p\mathbb Q(\mathcal B)^{1-1/p}.
$$
由 (2) 得 (1)。

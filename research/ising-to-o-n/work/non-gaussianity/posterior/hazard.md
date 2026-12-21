# 高斯与独立钉扎的整条观测历史

[逐点时钟](clock.md)通过控制一次揭示损失，能先固定几乎所有合格点列。若只要求真实历史的联合概率，则无需隔离邻点，能给出带常数的指数尾下界。在弱高斯场中也有同一个公式。

取[弱场检验](excess.md)全部前提，增长上界记为 $X=X_R\le R^{q+o(1)}$，$q<2$。使用同一过去薄盒 $D$ 和正时间窗 $U$。下列第二种观测额外要求 $X/R^{3/2}\to\infty$。

* 在原始实自旋表 $S$ 上观察 $Y_t=tS+W_t$，$W_t$ 为独立标准布朗运动。取 $K_t=\|\operatorname{Cov}(S\mid Y_t)\|_{\rm op}$。
* 在 $D$ 全部点上放独立速率一的指数时钟，响铃即读真角度。此时 $p(t)=1-e^{-t}$。取 $K_t=\mathfrak R_{R,p(t)}$，即[给定已读角度的单点函数方差比](reveal.md)，涉及全部未读点。

存在充分慢的 $T_R\to\infty$，$T_R\le\log R$，令 $a=T_R/X$。取 $0<b=b_R\le1/2$，$bR/\log R\to\infty$。两种试验各有 $c,C>0$，使对所有 $s\ge0$，
$$
 \boxed{\quad
   \Pr\left\{\int_a^b K_t\,dt\ge s\right\}
       \ge c e^{-s}- C\left(\frac{\log R}{bR}\right)^2 .
      \quad}                                                         \tag{1}
$$
取 $b=1/\log^2 R$。则 $\mathbb E\exp(\int_a^b K_t\,dt)\gtrsim\log R$，且对每个固定 $0<\kappa<2/q$，
$$
   \Pr\left\{\sup_{a\le t\le b}t K_t\ge\kappa\right\}
                      \ \ge\ c'\left(\frac{a}{b}\right)^\kappa
                      \ \ge\ R^{-q\kappa-o(1)} .                     \tag{2}
$$
这里的时间允许依赖整条历史，故与[确定时刻分位数](excess.md#弱场上的检验)的量词不同。高斯时可进一步要求 $|Y_t|_\infty\le C_1\sqrt{t\log R}$ 对所有 $a\le t\le b$ 成立，只把 $c'$ 减半。把该区间分成 $O(\log R)$ 段倍增区间后，用布朗最大值尾及 $|S|_\infty\le1$ 对全部坐标取并即可。在一次高斯报告 $Y_t/\sqrt t$ 的对数密度中，海森矩阵最大特征值为 $t K_t-1$，所以 $\kappa>1$ 对应正曲率。

## 同一个停止公式

记 $\mathcal F_t$ 为已有记录。高斯时在给定 $Y_t$ 后此前布朗桥不再提供自旋信息，钉扎时给定集合后具体到达时间也不再提供信息。由[弱场两端方差 (5)](excess.md#两个精度的方差)或[真自旋两端方差](reveal.md#逐点揭示的导数)，分别有对整个 $[a,b]$ 固定的有界复函数 $V$，$|V|\le B$，使
$$
   v_t=\operatorname{Var}(V\mid\mathcal F_t),\qquad
   \mathbb E v_a\ge c_0,\qquad
   \mathbb E v_b\le C_0\left(\frac{\log R}{bR}\right)^2.
$$
钉扎时用 $p(a)\le a$、$p(b)\asymp b$。写 $v_t=\mathbb E[|V|^2\mid\mathcal F_t]-|\mathbb E[V\mid\mathcal F_t]|^2$，则
$$
             dv_t=dM_t-g_t\,dt,\qquad 0\le g_t\le K_{t-}v_{t-}.
$$
高斯时 $g_t=\|\operatorname{Cov}(V,S\mid\mathcal F_t)\|_{\rm HS}^2$，将实虚两行分别计入，用[滤波恒等式](../../periodic-threshold/filter.md#滤波恒等式)即可。钉扎时 $g_t$ 为[揭示导数 (6)](reveal.md#逐点揭示的导数)右侧第一行的内和，在跳前计算，因为每个未读点以速率一到达。两种情况下 $M$ 均为鞅，$K_t\le |D|$。

设 $H_t=\int_a^t K_u\,du$。由乘积公式，$v_t e^{H_t}$ 是次鞅。停止于首次 $H_t\ge s$ 或 $b$。累计量连续，故
$$
              c_0\le e^s\left(B^2\Pr(H_b\ge s)+\mathbb E v_b\right).
$$
这给 (1)。在 $0\le s\le2\log(bR/\log R)-C_2$，取 $C_2$ 足够大，右尾下界至少为 $c e^{-s}/2$。乘 $e^s$ 积分给指数矩结论。取 $s=\kappa\log(b/a)$，此值仍落在该区间，给出 (2)。论证也可把 $K_t$ 换成实际损失率 $g_t/v_{t-}$，零分母处取零。

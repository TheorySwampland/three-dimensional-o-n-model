# 收缩观测区上趋近二的响应阈值

沿用[变薄观测区](strip.md)的三维临界 XY 自由态及单尺度增长前提。写 $X=X_R$，$A_R=2+\max_{j\le R}X_j/j^{3/2}$，$\Gamma_R=A_R^4\log^{3/2}(2+R)$。取 $H\to\infty$，$H\le c R$，假设
$$
              r=\limsup_R\frac{\log\Gamma_R}{\log H}<\tfrac14 .
$$
此处没有假定高斯极限、整面预测差或临界指数。可直接取足够大的固定对数幂的 $H$，只要 $A_R$ 允许所写的严格不等式。

## 结论

任取
$$
        0<\alpha<\tfrac23(1-r),\qquad
      1<\kappa< \frac{\frac43(1-r)-\alpha}{1-\alpha}.                \tag{1}
$$
置 $v=H^{-\alpha}$，$a=c_1/(v\log^{1/3}(3/v))$。存在确定的长方体壳 $D$，支在固定的宏观过去薄盒内，厚度 $\asymp vR$。对 $U_D=(s_i/\sqrt X)_{i\in D}$ 及独立布朗运动的报告 $Y_s=s U_D+W_s$，记 $C_s=\operatorname{Cov}(U_D\mid Y_s)$。存在确定时刻 $a\le s_R\le H$，有
$$
 \boxed{\begin{aligned}
       \Pr\left\{\int_a^H\|C_s\|_{\rm op}\,ds
                  \ge\kappa\log(H/a)+1\right\}
               &\ge c_\kappa (a/H)^\kappa,\\
       \Pr\{s_R\|C_{s_R}\|_{\rm op}>\kappa\}
               &\ge c_\kappa (a/H)^\kappa/(v H^{5/2}) .
   \end{aligned}}                                                    \tag{2}
$$
第一行要求某时刻 $s\|C_s\|_{\rm op}>\kappa$，该时刻允许看完整条历史。在两种事件中，还可同时要求所有 $a\le s\le H$ 满足
$\|Y_s/\sqrt X\|_\infty\le C\sqrt{(s/X)\log R}$，只将右端常数减半。这由布朗运动在倍增区间的最大值上界及 $H\le cR$ 得到。

若 $r=0$，则沿任意这样的半径和 $H$，可以缓慢对角选取 $\alpha\uparrow2/3$ 和 $\kappa\uparrow2$，得到
$$
 \boxed{\begin{aligned}
   \Pr\left\{\sup_{H^{2/3-o(1)}\le s\le H}
                         s\|C_s\|_{\rm op}\ge2-o(1)\right\}
                &\ge H^{-2/3-o(1)},\\
   \Pr\left\{s_R\|C_{s_R}\|_{\rm op}\ge2-o(1)\right\}
                &\ge H^{-5/2-o(1)} .
  \end{aligned}}                                                     \tag{3}
$$
这里的下端可直接取上述 $a$，$s_R$ 是确定时刻。对应的标准化报告对数密度最大曲率至少为 $1-o(1)$。若只要求固定的 $1<\kappa<2$，两种概率下界可分别取 $H^{-\kappa/3-o(1)}$ 及 $H^{-11/6-\kappa/3-o(1)}$。在全局高斯反设及无纯接触协方差子列时，可在[上纪录序列](../spectrum/rank.md)上取 $\log\Gamma_R=o(\log H)$、$\log H=o(\log R)$。

## 证明及低端比较

按[选择连续壳段](strip.md#取条件预测变化较少的一段)取 $D,V$。这里需要的唯一厚度条件是 $(\Gamma_R/H)^{2/3}=o(v)$，由 (1) 成立。对 $F(s)=\mathbb E\operatorname{Var}(V\mid Y_s)$ 仍有
$$
          F(H)\le C v^{-1}(\Gamma_R/H)^{4/3}.
$$
低端改用[多边消去后的薄区估计 (1)](depth.md)。$D$ 是六个薄层的子集，$V$ 仍逼近固定未来磁窗的真过去预测。有限的常数可由 $c_1$ 吸收。因此 $F(a)\ge c_2>0$。由 (1)，
$$
      F(H)(H/a)^\kappa
          \le C H^{\alpha-\frac43(1-r)+\kappa(1-\alpha)+o(1)}=o(1).
$$
后续分别按[停止公式](../posterior/hazard.md#同一个停止公式)和[厚度相关的协方差上尾](strip.md#两种时间)积分即得 (2)。取极限给 (3)。

同一个 $D$ 上，在精度达到 $a$ 以前有反向控制。对任意固定 $0<\epsilon<\alpha$，由[整条低端历史 (2)](depth.md)在 $T=H^{\alpha-\epsilon}$ 取 $p=\lfloor H^{\epsilon/2}\rfloor$，得到
$$
      \Pr\left\{\sup_{s\le H^{\alpha-\epsilon}}
                               s\|C_s\|_{\rm op}\ge1\right\}
               \le \exp(-c_\epsilon H^{\epsilon/2}\log H).
$$
这里还用到 $T\|A\|\lesssim H^{-\epsilon}$。不能把这个上界直接移到 $s\asymp H$，也不能由 (2) 推出在外面再加全盒同精度报告后，仍有同样大小的正曲率。

# 从自然剂量到完全读出的整段稳定性

**原格推导，待复核。** 沿用[半阶差分表](rough.md)的 W、H 及全部记号。假设 $I(T:s_\Lambda\mid D)\le C$，例如给定真角后两端分开的常用几何、$D$ 为空，可由[有隙整端估计](../tilt/information.md)取得。也可取有限终端。把旧报告 $Y$ 改成所有 $\Lambda$ 位置、两色齐全、逐点精度 $t$ 的白报告 $Y_t$。这次 $t$ 不设上限。另加与其独立用噪声的报告 $V$，令其精度矩阵为 $M$。用
$$
     K_R=C R^{-1}\sqrt{-\Delta_{\rm lat}}+C R^{-2} I
$$
在 $\Lambda$ 上的压缩作上界。

## 全对数积分

对所有 $0\preceq M\preceq K_R$，一致有
$$
    \boxed{\qquad
         \int_{1/\chi_R}^{\infty}
            I(T:V\mid D,Y_t)\,\frac{dt}{t}
                                   \le C' R^{-\epsilon}.
              \qquad}                                              \tag{1}
$$
在低端的任意固定倍数区间内可直接用[固定剂量界 (2)](rough.md#三维分档表可同时增读)。在整段不需要 $I(T:V\mid D,Y_t)$ 随 $t$ 不增。结论允许 $T$ 是两个真端的联合记录。

取[分档正交投影](rough.md#三维分档表可同时增读) $Q_h$。将 $V$ 整体换成各档独立报告 $V_h$，精度为 $\mu_h Q_h$，
$$
        \mu_h=\frac{C_1 h^{-1+\eta}}{R},
                \qquad 0<\eta<2\delta-1 .
$$
用该文 (5) 的证明使之上盖 $M$ 即可。在每个给定 $t$ 下从粗到细读，$W_h$ 为 $D$ 和严格更粗资料，记 $J_h(t)=I(T:V_h\mid W_h,Y_t)$。这些前缀不使用 $t$ 可变的噪声。令
$$
                   t_h=\frac{h/R}{\chi_h}\ge c/\chi_R .
$$
若 $1/\chi_R\le t\le t_h$，按[新增报告 (6)](basis.md#一次新增报告的信息)取旧精度费用 $v\asymp h/R$，新增费用 $u\asymp\chi_h\mu_h$，得
$$
            J_h(t)\le C(h/R)^{p-3} h^{-\zeta},
          \qquad p>3,\quad \zeta=2\delta-1-\eta>0 .                \tag{2}
$$
空区间忽略。确实 $\sum_{l\ge h}\mu_l\le C\mu_h\le C t_h$，低端的下限条件由常数调整。$h=R$ 时改用[体积原界 (4)](basis.md#整表回归以后再作局部估计)。

再记 $H_h(t)=I(T:Y_t\mid W_h)$。由于 $V_h$ 的精度不超过 $\mu_h I$，由降级及高斯拼接
$$
                   J_h(t)\le H_h(t+\mu_h)-H_h(t).
$$
函数 $H_h$ 不减，且由数据处理及 $W_h$ 的产生方式有
$$
       0\le H_h(t)\le I(T:Y_t,V_{>h}\mid D)
                                     \le I(T:s_\Lambda\mid D).
$$
对任意 $u_0>0$，按照 $H_h$ 的正增量先积分 $t$，即有
$$
              \int_{u_0}^{\infty} J_h(t)\,\frac{dt}{t}
                                \le C\mu_h/u_0 .                   \tag{3}
$$
直接在 $t_h$ 起算会在最细档丢掉小量。令 $0<\xi<1/(p-1)$，取 $u_0=t_h(R/h)^\xi$。对 $t_h\le t\le u_0$，同样用新增报告 (6)，只须以 $(h/R)^{1-\xi}$ 作旧精度费用。这段上 (2) 右端把 $p-3$ 换成 $p-3-\xi(p-1)$。为使这一幂为正，进一步取 $\xi<(p-3)/(p-1)$。两段对数长度合计至多 $C\log(2R)$，而 (3) 的费用至多 $C(h/R)^\xi h^{-\zeta}$。所有项按二幂 $h$ 求和，得到 (1)。

## 允许有号的矩阵运动

令 $B_\lambda$ 为支在 $\Lambda$ 上的实对称矩阵，分段连续可微，
$$
        -K_R\preceq B_\lambda,\ \partial_\lambda B_\lambda
                           \preceq K_R,\qquad 0\le\lambda\le1 ,
$$
即两个矩阵各有上述双侧界。在 $2\le u\le3$ 下置
$$
          M_{\lambda,u}=uK_R+B_\lambda,\qquad
                       A=tI+M_{\lambda,u}.
$$
记 $\mathcal F_A$ 为 $D$ 加上精度 $A$ 的实际高斯报告。写
$$
       a_i(F;A)=\operatorname{Cov}(F(T),s_i\mid\mathcal F_A).
$$
可在每份 $\mathcal F_A$ 后、每个参数处选终端二阶单位球中的任意测试。则
$$
 \boxed{\quad
   \int_{1/\chi_R}^{\infty}\!\frac{dt}{t}\int_0^1d\lambda
      \int_2^3du\ E\sup_{F,G}
               |a(F;A)^{\mathsf T}
                   (\partial_\lambda B_\lambda)a(G;A)|
                          \le C R^{-\epsilon}.
       \quad}                                                       \tag{4}
$$
确实对每份报告写 $v=E[s_\Lambda\mid T,\mathcal F_A]-E[s_\Lambda\mid\mathcal F_A]$。上确界至多 $E[v^{\mathsf T}K_R v\mid\mathcal F_A]$，来自矩阵序及条件 Cauchy。固定 $\lambda,t$，沿 $u$ 增精度，由高斯信息导数，积分期望至多将精度从 $tI$ 增至 $tI+4K_R$ 所获信息的两倍。此处只有总信息关于精度的矩阵序单调。用 (1) 即得 (4)。

例如固定事前的有界终端测试 $F,G$，模至多一。令
$C_{\lambda,u,t}=E\operatorname{Cov}(F,G\mid\mathcal F_A)$。其 $\lambda$ 导数为 (4) 的配对取负的期望。沿半正定方向用独立高斯增量和均值鞅得到该式，正定精度上的有限图积分可微，故对称方向由线性得之。于是 (4) 还上界
$$
       \int_{1/\chi_R}^{\infty}\frac{dt}{t}
                   \int_2^3\operatorname{Var}_{[0,1]}
                             (\lambda\mapsto C_{\lambda,u,t})\,du ,
$$
其中 $\operatorname{Var}_{[0,1]}$ 表路径总变差。

可取 $B_\lambda$ 为[最近邻缓变转角](rough.md#最近邻转角)的整个共轭矩阵差，转角为 $\lambda\varphi(x/R)$，其参数导数有相同的形式界。这给匹配条件下完整同伦的估计。一次场的协方差也随精度变化而变化，尚不能直接用于保持同一份一次场的插值。

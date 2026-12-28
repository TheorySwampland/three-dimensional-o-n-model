# 一次和二次的三次坐标在换尺度时的准确差

**原格推导，待复核。** 本页 C115 用 [C114](mark.md#计数和权) 的层、$p,H_v,R$ 及任意一份[共同远壁行](../extended/terminal.md#一张固定的远壁)，时间记为 $s$，$R_s=e^s/p$，$R=R_t$。原格可用长窗口，$p$ 固定。令 $w$ 为 [真实速度及尾](../extended/stress.md#结论) 的上盖，$\eta>0$ 满足在任意所用的固定倍数 $L$ 内
$$
                        w(s)\lesssim d^{\gamma+\eta}.
$$
用 $a=d^{\gamma+o(1)}$ 指 [单个绝对活动](../sixshell/unit.md#结论) 的三次非磁系数之模，$\lim f_{|z|}/a=v_*$。物理速度本身仍记 $v(t)$。底能三的非磁正底轨道和空间用 $S_{\rm bot}$。$M(s)=\mathfrak B_3(Z_s^0)$ 是 [实际定标](../extended/moving.md#结论) 的三次矩阵，包含全部实对称三次层，未先取荷的对角元。可改为 [对称矩阵 $D_*$](../extended/codazzi.md#结论)，只差 $O(w)$。特别 $T_3(s,u)=e^{-uM(s)}+O_u(w_{\rm loc})$，$w_{\rm loc}=\sup_{|r-s|\le C_u} w(r)$。$T_h$ 在其余有限能带上用相同的记号。

取径向 $C^\infty$ 截断 $\theta$，$0\le\theta\le1$，在原点邻域为一，在给定小半径外为零。用本层字母位移记
$$
            X_s=R_s^3 H_0,\qquad
            Y_s=\tfrac12 R_s^3 H_0
                     \sum_{u\in\mathbb Z^3\setminus0}\theta(u/R_s)H_u .
$$
所有实例固定选位规则，位置按每次平移一同平移。以 $\lambda_{h,s}$ 表准确行，读到固定高带 $D$，取 $D>100(\gamma+2)/\alpha$。以下 $\lambda$ 与 $T$ 使用同一份真实列及同一张终止壁，$\operatorname{supp}Y_s$ 内给小壁时半径严格大于 $\operatorname{supp}\theta$。写
$$
             x_h(s)=\lambda_{h,s}X_s,\qquad y_h(s)=\lambda_{h,s}Y_s,
       \qquad f(s)=P_{\rm x}x_3(s),\qquad
             e(s)=P_{\rm x}(x_3(s)-y_3(s)).
$$
$P_{\rm x}$ 是所有非磁荷的投影。单位为 $R_s$ 个字母格胞。声明主结果只用 $s=t+O(1)$。所需中间估计可扩展到 $|\log(R_s/R)|\le\alpha L/3$。

## 换算

有
$$
 \boxed{\begin{aligned}
      f(t)/a,\ e(t)/a&\longrightarrow v_*,\\
        f(t+l)&=P_{\rm x}T_3(t,l) f(t)+o(a^2),\\
        e(t+l)&=P_{\rm x}T_3(t,l) e(t)
                   -2\pi l\, a^2 P_{\rm x}\mathcal C(v_*,v_*)+o(a^2)
                      \qquad (l\text{ 固定}).
 \end{aligned}}                                                       \tag{1}
$$
$\mathcal C$ 是基点正三角形的三次张量，按欧氏两点内积读成双线性向量。这里 $2\pi$ 来自有序对除二和三维立体角。式子在同层的任意固定平移 $l$ 使用同一 $\theta$，不重选实际活动。不能单从第一行把末行的 $T_3 e$ 改成 $T_3 f$，因为 $|y_3|=o(a)$ 还不足以估其相对于 $a^2$ 的漂移。

## 单枚的整份系数

预选 $\alpha<\eta/1000$，以 $\delta>0$ 记不超过一的三次能隙下界。先定 $\alpha,\delta,D$，再把 (1) 所用的 [C114 (1)](mark.md#计数和权) 精度损失 $\sigma$、各处的矩精度损失及 $\xi$ 取得远小于 $\alpha\delta/(1000(D+1))$。以下可取某个 $\kappa>0$，例如 $\alpha\delta/100$，使在上述中间时段有
$$
 \begin{aligned}
          x_h(s+l)&=e^{(3-h)l}T_h(s,l)x_h(s),\\
     |P_{\rm m}x_h(s)|&\le d^{2\gamma-10\alpha}
                                                          \quad (h\le D),\\
       |x_3(s)|&\le d^{\gamma-\kappa/10},\qquad
                \sum_{h\ne3}|x_h(s)|\le d^{\gamma+2\kappa},\\
          X_s&=\sum_{h\le D} W_h(s)x_h(s)+O_m(d^{5\gamma+5}).
 \end{aligned}                                                       \tag{2}
$$
第一式适用于两时刻在同段的任意 $l$，因输入只变 $R_s^3$。末项的 $m$ 可在任意给定的小正比例壁读取，常数随比例变。

说明这些幂。以 $d^{-2\xi}$ 为初壁，C114 给 $H_0$ 的真一阶 $d^{2\gamma-\sigma}$ 及自由一阶 $d^{\gamma-\sigma}$。高带误差按 [扣尽全带 (3)](../extended/terminal.md#扣尽全带后的衰减) 的任意高截止版，有 $R_s^3(d^{-2\xi}/R_s)^D$ 乘固定常数，足够。对各个 $h$，初行有共同界，准确换算到 $s$ 给
$$
              |x_h(s)|\le R_s^{3-h}d^{\gamma-2\sigma-2D\xi}.
$$
使用了任意固定倍 $L$ 上 $T_h^{\pm1}\le d^{-o(1)}$。这已给三及以上两行。

为控制磁块，在 $s$ 处取 [磁模板外测 (1)](../activation/split.md#外测给一份有界投影)，读至本次 $D$。它有固定模界且在磁块有共同有界逆。配 $X_s$ 只付其真一阶。配 $W_h P_{\rm x}$ 以 [分块 (4)](../activation/block.md#对真实列和换算的结论) 付至多 $C d^{\gamma-\sigma}$，再乘刚得的全系数上盖，合计小于第二行所留幂。对低于三的非磁块可再用 [低层磁图 (1)](../extended/lowgraph.md#结论)，因为原输入逐值不超过 $R_s^3$。若用不同截止的终止行，按[更换终点](../activation/row.md#远处由小一阶测试读出)在这份输入上比较，终点余量除 $L$ 趋向无穷，故可保留任意固定幂。至此得 (2)。高截止和 [Z86 的原行](../sixshell/cubic.md#结论) 中相同低层的定标保持一致，对 $H_0$ 的系数 $f$ 也只相差任意高幂。

在 $s=t$，$f(t)/a\to v_*$ 的理由如下。逐值 $0\le H_0\le 2|z_0|$。对 $H_0$ 和 $2|z_0|-H_0$ 的非磁三次项可用 [Z87 (1)](../sixshell/activity.md#在单个时刻取高度) 的正号证明，后者仍有同样的有界计数及磁项扣除，必要时先除二。若 $|f(t)|/a$ 无界，则两者用 $|f(t)|$ 归一给两个非零且互负的正向量，矛盾。所取极限上的各项因而满足 $0\le\lim f_\chi(t)/a\le2(v_*)_\chi$。对 $(v_*)_\chi>0$ 的每条荷，用 [同层的近满盒](../sixshell/fullwall.md#结论) 取 $T_\chi=1/(8a(v_*)_\chi)$，已得 $T_\chi|f(t)|=O(1)$。由 [C111 (3)](calibrate.md#假设与结论) 的低权指标版本，得到 $f_\chi(t)/a\to(v_*)_\chi$。这里若要在大活动存在性中要求 $j_0$ 很小，只是把既有的更小权命中事件扩大。结合 (2) 及 [跨磁块的换算 (4)](../activation/block.md#对真实列和换算的结论)，得 (1) 关于 $f$ 的两项。

## 成对的壳

对固定 $l$，在 $s$ 的单位取
$$
           G_s(l)=\frac1{2R_s^3}\sum_{u\ne0}
                \big(\theta(e^{-l}u/R_s)-\theta(u/R_s)\big)
                       \,X_s(0)X_s(u).
$$
$X_s(u)=R_s^3H_u$。两处共用原私有处理，所用的 $u/R_s$ 在严格分离的紧壳上。原始读数有准确恒等式
$$
 \begin{aligned}
        Y_{s+l}&= e^{3l}(Y_s+G_s(l)),\\
        y_h(s+l)&=e^{(3-h)l}T_h(s,l)
                            \left(y_h(s)+\lambda_{h,s}G_s(l)\right) .
 \end{aligned}                                                       \tag{3}
$$
若 $l$ 很大，$\lambda_{h,s}$ 先送到一张固定更大壁再乘逆换算。由 [C114 (1)](mark.md#计数和权) 的指定一对估计，对任一所需的外壁
$$
                    m(Y_s)+\sum_{h\le D}|y_h(s)|
                               \le C R_s^6 d^{2\gamma-2\sigma}
                               \le d^{2\gamma-10\alpha}.            \tag{4}
$$
故 (1) 中 $e$ 的极限及其磁块漏入费用都已得到。

对 $s=t+O(1)$，将 (2) 代入 $G_s(l)$，两枚分离点都可保留 $W_3(s)f(s)$，在任一带余量的外壁 $m$ 误差为 $O_l(d^{2\gamma+\kappa})$。用[准确行 (6)](../extended/terminal.md#带投影的全纯读数)，在极限中只须对基点的两点作球面展开。按 [三次点对的远壁系数](../extended/outer.md#结论)，或直接由 [径向融合](../copy/fusion.md#球内向量)，
$$
       \lim a^{-2}\lambda_{3,s}G_s(l)=
          \tfrac12\int
                (\theta(e^{-l}z)-\theta(z))
                      |z|^{-3}\mathcal C(v_*,v_*)\,d^3z
                  =2\pi l\,\mathcal C(v_*,v_*).
$$
这里 $\lambda_{3,s}$ 只读三次实对称层。径向积分用 $-\int_0^\infty\theta'(r)dr=1$，方向积分给 $4\pi$。非标量的三次项在球平均后消失。Riemann 和的一致性来自固定分离紧集上的点表、格差及远壁误差，且 $R_s\to\infty$。由 (3) 及 $(1-P_{\rm x})y_3$ 的 (4) 上界，得到 (1) 末行。

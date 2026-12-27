# 一处的不同场路数与远处的真实占用

研究推导，待复核。取[一般远窗](probe.md)的三维最近邻模型、固定 $N\ge2$、有序紧区间 $J$，$\alpha=N/2$。先在沿 $T$ 的正齐次场偶环面上取[实配对图](../neutrality/thermal.md#边界密度)，送体积无穷后撤场。在 $x$ 计不同的场腿至场腿开路数 $L_x$，每条经过该处的开路不论重访几次只算一次。在原点计
$$
              V_0=\tfrac12\sum_{j\sim0} n_{0j},
             \qquad U=\tfrac12\sum_{j\sim0}s_0\cdot s_j .
$$
$n_{0j}$ 是该条普通边的副本数，$V_0$ 不计场腿。下文只用联合读数的上述迭代极限，不预设已在无限格上辨认每条无穷路。记
$$
          p_k=\Pr(L_x=k),\qquad d_k=k(k+\alpha-1),\qquad R=|x| .
$$

## 全部分层的响应

存在 $\sigma>0$ 和 $C<\infty$ 使以下各式在 $J$ 上一致，$k\ge0$，
$$
 \boxed{\begin{aligned}
     \operatorname{Cov}(V_0,\mathbf1_{L_x=k})
         &=\frac{\beta\rho'}{8\pi^2\rho^2 R^4}
                        [d_k p_k-d_{k+1}p_{k+1}]
                    +O\left(\frac{C^{2k+1}}{(2k)!} R^{-4-\sigma}\right),\\
     \operatorname{Cov}(V_0,\mathbf1_{L_x\ge k})
         &=\frac{\beta\rho'}{8\pi^2\rho^2 R^4} d_k p_k
                    +O\left(\frac{C^{2k+1}}{(2k)!} R^{-4-\sigma}\right).
 \end{aligned}}                                                     \tag{1}
$$
因此对实函数 $f$，只要 $\sum_k |f(k)| C^{2k}/(2k)!<\infty$（可增大 $C$），便有
$$
     \lim_{R\to\infty} R^4\operatorname{Cov}(V_0,f(L_x))=
      \frac{\beta\rho'}{8\pi^2\rho^2}\,
          \mathbb E\{d_{L_x}[f(L_x)-f(L_x-1)]\}.                    \tag{2}
$$
零次项约定为零。右边的负号移入方括号后是每次减一、在 $k$ 的速率为 $d_k$ 的纯死过程生成元。若 $\rho'<0$，按原点的普通占用作微弱正倾斜，远处场路次数的首阶变化就是这一过程向前运行，时间系数为 $-\beta\rho'/(8\pi^2\rho^2 R^4)$。

每个 $p_k$ 严格正。还存在 $c_J>0$ 使对 $1\le k\le c_J\sqrt{\log R}$ 有
$$
 \boxed{\quad
      \frac{R^4}{d_k}
          [\mathbb E(V_0\mid L_x\ge k)-\mathbb E V_0]
       = \frac{\beta\rho'}{8\pi^2\rho^2}\,
                       \frac{p_k}{\Pr(L_x\ge k)}
                               +O_J(R^{-\sigma/2}),\qquad
      \frac{p_k}{\Pr(L_x\ge k)}=1+O_J(m^2/(k+1)^2).
       \quad}                                                       \tag{3}
$$
上述比值在 $J$ 上一致离开零。当靠近有限退序端点时，$m\to0$，最后的 $O$ 常数实际只需用到整个正紧温区。在 $k\to\infty$ 而仍处该窗口时，还可将 $L_x\ge k$ 换成 $L_x=k$，主项里的比值换成 $1-d_{k+1}p_{k+1}/(d_kp_k)=1+O(m^2/(k+1)^2)$。

## 用整函数提取一个次数

有限图单点自旋相对均匀先验的密度只依赖 $t=T\cdot s_x$，记作 $P(t)$。另以 $P_D(t)$ 表示带中心化插入 $D=U-\langle U\rangle$ 的有符号密度。令
$$
                     c_k=\frac{(1/2)_k}{(\alpha)_k} .
$$
在 $x$ 不接触原点星时有精确式
$$
       p_k=c_k[t^{2k}]P(t),\qquad
       \operatorname{Cov}(V_0,\mathbf1_{L_x=k})
                     =\beta c_k[t^{2k}]P_D(t).                       \tag{4}
$$
此处暂用有限图的记号。第一式先不在 $x$ 配对，来自场腿而终止于 $x$ 的段给一因子 $t$，其它返回段给一。取 $2k$ 段后在 $x$ 补完配对，恰有 $k$ 条不同场路访问 $x$，详见[边界密度](../neutrality/thermal.md#边界密度)。此项只用单球矩，也适用于 $N=2$。第二式在有限图仅将原点六边乘 $e^{s/2}$ 后微分，计数给 $V_0$，原自旋给 $\beta U$。特别 $\mathbb E V_0=\beta\langle U\rangle$。

说明系数提取及极限。令 $B=\beta\sum_{j\sim x}s_j+hT$，$h$ 为所用场。对 $x$ 作单次 Gibbs 更新，用
$$
    A_t(B)=\frac{\int \exp\{B\cdot[t T+\sqrt{1-t^2}\,v]\}\,dv}
             {\int_{S^{N-1}} e^{B\cdot w}\,dw},
$$
$v$ 在 $T^\perp$ 内的单位球面均匀，包括一维的两点。开平方的分支不影响积分，奇项相消，故为 $t$ 的整函数，且在 $|t|\le s$ 上任意固定阶关于邻点的光滑范数至多 $C_l e^{C_l s}$，小场上一致。于是 $P(t)=\langle A_t(B)\rangle$，$P_D(t)=\langle D A_t(B)\rangle$，二者在体极限及撤场时在每个复紧集上一致收敛。故 (4) 所用读数及指数矩都在指定极限存在。也可在原点保留小复星改权，未归一的局部读数仍这样收敛，除以原实配分即可得到 $V_0$ 和 $L_x$ 的联合生成函数。

## 球面 Laplace 算子在幂系数上只移一步

现在 $P$ 为零场沿 $T$ 的纯态单点密度。对实 $t\in[-1,1]$，$F=A_t(B)$ 对应取 $x$ 处单球先验沿 $T$ 投影恰为 $t$ 的条件概率作插入。把磁化方向转到 $n$ 时有
$$
        u_F(n)=\int P\big(n\cdot[tT+\sqrt{1-t^2}v]\big)\,dv.
$$
因此
$$
            \Delta_S u_F(T)=(1-t^2)P''(t)-(N-1)t P'(t)=:\mathcal D P(t).
$$
两边都是整函数，故对复 $t$ 也成立。[单窗公式 (2)、(3)](probe.md#单窗先取轴对称部分)用在该局部光滑测试上给
$$
       P_D(t)=-\frac{\rho'}{32\pi^2\rho^2 R^4}\mathcal D P(t)
                      +O(C e^{C|t|} R^{-4-\sigma}) .
                                                                    \tag{5}
$$
估计对复测试拆实部虚部即可。注意这里 $A_t$ 是固定支撑且光滑，实轴的渐近式没有直接作解析延拓。对 (5) 的误差在半径 $2k+1$ 的圆上用 Cauchy，增加常数后得到 (1) 中的阶乘余项。

由 $c_{k+1}/c_k=(2k+1)/(2k+N)$，直接有
$$
    c_k[t^{2k}]\mathcal D P(t)
           =4d_{k+1}p_{k+1}-4d_kp_k .
$$
代入 (4) 即得 (1) 首式。其尾和给次式，再求和分部得 (2)。

## 每个次数的下界与相对误差

$P(t)$ 的系数 $a_j=[t^j]P(t)$ 非负。又
$$
           \frac{a_{j+1}}{a_j}\le \frac{a_1/a_0}{j+1},
                   \qquad a_1/a_0\le C m .
$$
前者用[两组场的乘积逼近](../neutrality/orthogonal.md#两组的分式)及 Newton 不等式，可先在有限图作再取极限，两处通向原点的外场因子 $e^{h t}$ 也可先用 $(1+ht/l)^l$。后一式因 $m\ge a_1/N$，且 $a_0$ 有正下界，由一次 Gibbs 更新得到。若某个系数为零，后续不等式先按不除分母的形式使用。于是
$$
         p_{k+1}\le C\frac{m^2}{(k+1)^2}p_k,\qquad
         \Pr(L_x\ge k)\le (1+C' m^2/(k+1)^2)p_k .                  \tag{6}
$$
尾和用后续各项的阶乘衰减，常数在整个正紧温区有效。

另一方面，[场路次数 (1)](../neutrality/thermal.md#一个固定平面的余项)和[圆周整数荷下界](../../../ising-to-o-n/work/embedding/charge-axis.md#整数电荷的二次幂下界)给出
$$
    \Pr(L_x\ge k)\ge
      \mathbb E\frac{(L_x)_{\underline k}}{(\alpha+L_x)_k}
        =\nu_T (T_x+\mathrm i Y_x)^{2k}\ge m^{4k^2}.
$$
两分量的次数恒等式同样只须在 $2L_x$ 段上用单球同号矩。最后一个不等式可先固定包含 $T,Y$ 平面的半径，用条件角图的整数荷下界，将半径的 $2k$ 次幂减小为 $4k^2$ 次幂，再用 Jensen。由 (6)，$p_k\ge c\, m^{4k^2}$。因此选充分小的 $c_J$，可在 (1) 除以 $p_k$ 或尾概率后仍保留 $R^{-\sigma/2}$，得到 (3)。

## 靠近有限右端时的检验

若有序分支有有限右端 $b$，取内部 $u$。令 $k=k(R)$ 为任意趋于无穷且 $k=o(\sqrt{\log R})$ 的整数。对任意射线上的 $|x|=R\to\infty$ 格点列，(3) 及[退序时刚度消失](../../../ising-to-o-n/work/uniform-phase-diagram/ordering/stiffness.md)给
$$
    \lim_{v\uparrow b}\lim_{R\to\infty}
      \int_u^v \frac{8\pi^2 R^4}{\beta d_k}
        [\mathbb E(V_0\mid L_x\ge k)-\mathbb E V_0] \,d\beta
                      =-\infty .
$$
事实上内极限为 $1/\rho(u)-1/\rho(v)$。可同样要求恰好 $k$ 条路访问。取一个固定 $k\ge1$ 并按 (3) 的比值归一，也有相同结论。与此相对，在 $x=0$ 时 $V_0\ge L_0$ 于撤场极限几乎处处，因为本点场腿的期望至多 $h$，故高阈值时同地的条件占用严格增加。尚未证明远处条件占用差有防止上述积分发散的下界。

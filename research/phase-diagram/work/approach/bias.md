# 窄相界要求被动端对一次活动切口的偏置发散

研究推导，待复核。取[场路宽度](width.md)的 $N=3,4$ 真实易面图，活动场为零，$q\ge0,\ h>0$。给定活动平方表 $a_i=X_i^2+Y_i^2$ 后以尖括号记条件角均值，半径表边缘以 $E$ 记。记 $e=e_1,\ z=\kappa/\gamma$。定义表上的三个非负量
$$
 \begin{aligned}
    B&=\langle Z_e\rangle/h,\qquad
                  F=\langle X_0 X_\Sigma\rangle,\\
    L&=\gamma\sum_{i\sim j\ \text{有向}}
                          \langle X_0 X_i Y_jY_\Sigma\rangle .
 \end{aligned}
$$
$B$ 只用被动块，$F,L$ 只用活动块。零被动场时可将 $B$ 换成 $\langle Z_e Z_\Sigma\rangle$。用 $S=\chi_q=EF$，$\mathbf P$ 为两枚活动腿从零到整图的路律，$D$ 为其步数。设
$$
        \ell=\mathbf E D,\qquad
        \bar\ell=\mathbf E\frac{1-z^D}{1-z}
$$
在 $z=1$ 取连续值。

## 两个一端加权的等式

有
$$
 \boxed{\begin{aligned}
       E L&=S\ell,\qquad  E B=S\,\mathbf E z^D,\\
       6\gamma E[B F]&=S\bar\ell,\\
       6\gamma(1-z)E[B L]&=S(\ell-\bar\ell).
 \end{aligned}}                                                     \tag{1}
$$
第一行是一步切口及[场端换色](../stream/packet.md#一个保留长度的等式)。第二行沿同一路在第 $j$ 步切，后段改为被动 $Z$ 色，多出 $z^{D-j}$，把末端吸收到真实场。给定表后两段所属角块独立，两个端点都求和再除体积，故每方向给 $\gamma E[B F]$。第三行在前段任意再切一步，前两段分别用活动 $X,Y$。此时第一处割口有 $j-1$ 种选择，而原来第 $j$ 步割口的后段仍只有一份被动颜色。用
$$
       (1-z)\sum_{j=1}^D(j-1) z^{D-j}
                       = D-(1-z^D)/(1-z)
$$
即得第三行。各次切割保持局部腿数。若在给定表下直接作，两个活动颜色在条件圆周角图中的配对以实际振幅计。只有把一个活动段转成被动段时要先还原整球实配对，因而 (1) 是对实际表取平均后的公式。

令
$$
     G=\sum_i\langle X_0 X_iY_iY_\Sigma\rangle .
$$
则 $F,G$ 递增，$B$ 递减，而且
$$
              EL\asymp EG,\qquad E[BL]\asymp E[BG] .               \tag{2}
$$
前两项的单调性来自活动圆周 Ginibre，$G$ 的每一项按共同转动即 $1/8$ 倍的双正单负单负荷矩。被动场为非负同轴，故被动单点均值递增于被动平方，零场把它换成被动两点也同样。比较 (2) 用[实标签移动](triangle.md#沿路长度的二阶矩)将活动 $Y_j$ 并到 $i$。带 $B$ 时先把条件角均值乘回，变成带一枚额外 $Z_e$ 标号的实矩再除以 $h$，该色有非负同轴实场。近邻移动的统一费用不依赖 $h$。零场时为两枚 $Z$ 标签，先固定其末端再求和即可。

## 当前参数上的必要条件

在[相界过窄](width.md#若相界比平均步数倒数还窄)的设置，设 $Q_L L_*\to0$，三分量要求该页 (4)，或者[逐壳的充分条件](shell.md#对三分量宽度测试的作用)。则在该页首次 $\ell=A L_*$ 的参数上，有
$$
 \boxed{\qquad
      \frac{E[B G]}{E G}\ \ge\
            \frac{c}{Q_L L_*}\frac{E[B F]}{E F}.
             \qquad}                                               \tag{3}
$$
也就是说，按一次切口归一后在邻点读取被动场的响应，其均值要比只带活动两点时大一个发散倍数。两个活动密度各自都递增，按半径 FKG，它们下的 $B$ 均值都不超过真空均值。

确实由[场路衰减](width.md)可在该处取 $\mathbf E[D z^D]\le\ell/2$，且 $z\to1$。对 $D\ge2$ 有
$$
    \sum_{j=0}^{D-1}(1-z^j)
          \ge \frac{D-1}{2}(1-z^D),
$$
因 $1-z^j$ 凹。$D=1$ 的贡献至多 $(1-z)\ell$。故 $\ell-\bar\ell\ge c\ell$。在 (1) 两式间作商，
$$
        \frac{E[B L]/E L}{E[B F]/E F}
                 =\frac{\ell-\bar\ell}{(1-z)\ell\bar\ell}
                 \ge \frac c{Q_L L_*}.
$$
用 (2) 即得 (3)。

例如，只要下式中固定 $C$，就可排除上述异常窄度，
$$
               E[B G]\,E F\le C\, E[B F]\,E G .
$$
这是两个实际条件圆周正读数之间的比较，不要求在每个半径表上识别路长的随机序。由 (1) 还可见该比较的损失只需是 $o((Q_L L_*)^{-1})$。本页没有证明它。不能只由 $F,G$ 同向单调推断其比值单调。

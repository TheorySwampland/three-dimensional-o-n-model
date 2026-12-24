# 以另一条真实远边消去共同修正

研究推导，待复核。采用[加宽近区](reach.md)的假设和记号。$A=(o,a)$ 是归一化远边，$Q=(p,q)$，令 $o,q$ 各取宽 $s\le N$ 的独立光滑平均，$p$ 固定。以下各式含这两个平均，写 $R_{xy}=F_A(x,y)$。取另一个远标签 $a_0$，与 $p$ 相距至少 $2H$，令 $P=(p,a_0)$ 除以 $g(a_0-p)$，$w_y=g(a_0-y)/g(a_0-p)$。所有近标签均在内区。置
$$
           r=R_{pq},\quad B_{xy}=F_{A+Q}(x,y)-r F_P(x,y),\quad
           D_x=H_{A+Q}(x)-r H_P(x).
$$
$r$ 含 $q$ 的平均。参考端可随 $p$ 选择。

## 结论

均匀于 $|i-j|\le s^{1/2}$ 的活动点和上述标签，$D_i$ 不限，
$$
 \boxed{\quad
     |B_{ij}|+
     |\mathcal E_{A+Q}(i,j)-r\mathcal E_P(i,j)|
                      \lesssim_\circ s^{-1-1/50000},\qquad
     |D_i|\lesssim_\circ s^{-3/2}.
 \quad}                                                            \tag{1}
$$
$\mathcal E$ 定义见[扣除截距](gain.md)。本页目标是多取任一固定正幂。单用 $H_P(p)=(1-\delta)+O_\circ(N^{-2})$ 替代 $H_{A+Q}(p)/r$，还达不到所需精度。必须把第二个方程中的 $N^{-1}$ 项一同相减。

由[单源界](reach.md#可调用的估计)，$|R_{xy}|\lesssim_\circ 1/s$，$|H_A(x)|\lesssim_\circ s^{-2}$。另有
$$
               |R_{yq}-r w_y|\lesssim_\circ |y-p|/s^2.             \tag{2}
$$
当 $|y-p|\le s$，在 $R_{yq}$ 中将近标签平移回来，$o,q$ 两权的差分都给 $1/s$。远标签仍用多项式内插在原分母下给相对 $O_*(1/H)$ 的一次差分，沿远端盒对带权的原量用 $O_\circ(1/s)$。同理 $|w_y-1|\lesssim_*|y-p|/H$。更大位移用粗界即得。

## 两种测试的费用

在[连续插边方程 (1)](star.md#统一记号)中相减，得
$$
  b\mathcal L_x B_{xy}
     =-D_x g(x-y)+N^{-1}\big(\mathcal E_{A+Q}(x,y)-r\mathcal E_P(x,y)\big)
          +L_{xy}.
$$
$L$ 包括全部接触及 $-H_A F_Q-H_Q F_A$。有
$$
      |L_{xy}|\lesssim_\circ
           s^{-5/2}+s^{-2}K(x-p)+
                s^{-2}\mathbf1_{x=p}\langle y-p\rangle .          \tag{3}
$$
事实上 $|F_Q|\lesssim s^{-1/2}$，$|H_Q|\lesssim_* K(x-p)/s+s^{-2}+1/(N\sqrt s)$。$o,q$ 接触先固定该端，付 $s^{-3}$，余下的宽度足以抵消指定远腿的损失。$p$ 接触恰含 (2)、$-g(p-q)R_{py}$ 及 $-B_{py}/N$。$g$ 在 $q$ 上平均给 $O(1/s)$，$B_{py}=O_\circ(1/s)$ 用[活动窗 (2)](cluster.md#两边星与响应)的固定 $p$ 情形。这证明 (3)。

取
$$
               l=s^{1/2+1/20000},\qquad \phi=s^{-1/2}.
$$
在任意中心 $z$ 以半径 $l$ 的对角测试取 $D_z$。分部 $O_*(\phi/l^2)$，因 $W=s$，$F_P$ 的两个活动端宽 $u$ 时 $r F_P$ 即使损失 $\sqrt u$ 仍在 $O_\circ(\phi/u)$ 内。换核取[新界 (2)](reach.md#近区)并用 $D_z=O_\circ(1/s)$ 的初始界，这也来自[活动窗 (2)](cluster.md#两边星与响应)。$L$ 费用 $O_\circ(l s^{-5/2}+s^{-2})$，因 $K*K\lesssim 1$ 且行的一次矩有界。$r\mathcal E_P/N$ 的费用 $O_\circ(1/(Ns))$，由[双窗 (4)](reach.md#可调用的估计)及 $E_{xy}=\mathcal E_P(x,y)-\mathbf1_{x=p}F_P(x,y)$，接触行和一致有界。

关键是 $N^{-1}\mathcal E_{A+Q}$。以 $\mathcal A_z$ 记在任意宽 $u\le C l$ 盒上的平均。在较大距离 $t$、间距 $d$ 的层有
$$
 \mathcal A_z\left|\sum_{\rm layer} T^z_{xy}\mathcal E_{A+Q}(x,y)\right|
    \lesssim_\circ \phi\frac{d^2}t\min(d^{-1-1/100},u^{-1/10}).
$$
第一界按[扣除截距 (1)](gain.md#结论)在间距 $d$ 的双窗上计算。第二界固定 $x-z,y-z$ 后按该文 (2) 平移。对 $d\le u^{1/20}$ 用第二界，较大 $d$ 用第一界，再按 $t\gtrsim d$ 求和。由此
$$
      \mathcal A_z |D_z|\lesssim_\circ
         \phi/l^2+l s^{-5/2}+s^{-2}
                         +\phi u^{-1/2000}/N.                        \tag{4}
$$
$u=1$ 给 (1) 的末式。

以相同半径作 $B$ 的六维反演。边缘余项 $O_\circ(\phi/l)$。$D_x g(x-y)$ 在尺度 $u$ 一层乘 $O(u)$，由 (4) 合计
$$
          O_\circ\left(\phi/l+l^2 s^{-5/2}+l s^{-2}
                         +\phi l^{1-1/2000}/N\right).
$$
$L$ 按 (3) 需要 $O_\circ(l^2 s^{-5/2}+s^{-2}+l/s^2)$，最后一项在 $x=p$ 行用 $|y-p|\lesssim l$，这正是限制活动间距的原因。$N^{-1}$ 项在每个六维层用[扣除截距 (1)](gain.md#结论)及参考单源的 (4) 双窗界，总计 $O_\circ((\phi l^{99/100}+1/s)/N)$，含参考源的接触行。因此 $|B_{ij}|\lesssim_\circ s^{-1-1/20000}$ 在 $|i-j|\le C l$ 时成立。

## 再接一条边

固定 $V=(i,j)$，$|i-j|\le s^{1/2}$。先记
$$
      |H_{A+V}(x)|\lesssim_\circ s^{-4/5},\qquad
      |F_{A+V}(x,y)|\lesssim_\circ s^{-1/5}.                         \tag{5}
$$
第一式用[活动窗 (2)](cluster.md#两边星与响应)最后一行取 $d=1$。第二式用半径 $s^{1/5}$ 的六维反演。平滑余项 $O_*(s^{-1/5})$，$N^{-1}$ 项、$H_A F_V$、$H_V F_A$、$H_{A+V}g$ 以及 $o$ 接触即使全用上确界，乘 $s^{2/5}$ 已足够。$i,j$ 两接触用 $O_\circ(1/s)$ 乘行和。

以中心 $i$、半径 $h=s^{13/50}$ 的对角测试取
$$
                 H_{A+Q+V}(i)-r H_{P+V}(i).
$$
分部、换核及 $N^{-1}$ 项用 $O_\circ(\phi(h^{-2}+h/N))$。$o,q$ 两宽端接触只需 $O_*(h s^{-3})$。以下内指标记 $x,y$。

* $H_A F_{Q+V}$ 和 $H_{Q+V} F_A$ 花费 $O_\circ(h s^{-3/2})$。$H_{A+Q}F_V,H_VF_{A+Q}$ 合并参考项后成为 $D_x F_V(x,y)$ 和 $H_V(x)B_{xy}$，前者花费 $O_\circ(h s^{-3/2})$，后者按 $H_V$ 的两个峰和 $1/N$ 余项卷积，费用 $O_\circ(s^{-1-1/20000})$。
* $H_{A+V}F_Q$ 由 (5) 给 $O_\circ(h s^{-4/5-1/2})$。$H_Q F_{A+V}$ 由 (3) 前的 $H_Q$ 界和 (5) 给 $O_\circ(s^{-1/5}(s^{-1}+h s^{-3/2}))$。
* $V$ 的两接触行，含 $F_{A+Q}$ 的项与参考项合并后均可用 $B$ 的近对角界，因为 $|i-j|+C h\lesssim l$。分开的项 $F_A F_Q$ 只要 $O_\circ(s^{-3/2})$。

在 $x=p$ 行，扣去 $N^{-1}$ 项后还剩
$$
 \begin{aligned}
 &F_{A+V}(q,y)-r F_V(a_0,y)/g(a_0-p)
     -g(p-y)B_{ij}\\
 &\hspace{15mm}-g(p-q)F_{A+V}(p,y)-F_V(p,q)R_{py}.
 \end{aligned}
$$
$-R_{pq}F_V(p,y)$ 与参考项逐项抵消。第一行先将 $F_{A+V}(q,y)$ 写成 $F_{A+(y,q)}(i,j)$，用刚才的 $B$ 界，参考源取 $(y,a_0)$，分母是 $g(a_0-y)$。更换系数用 (2)，因 $|y-p|\lesssim h$，只需 $O_\circ(h/s^2)$。第二行用 $g$ 的宽窗平均、(5) 和 $q$ 的粗窗口界，至多 $O_\circ(s^{-6/5})$。行绝对和有界。代入 $\mathcal E$ 的定义即证 (1)。

这个比较保留 $H_P$ 的全部格点修正。没有把它作有限阶的形式展开。

# 近处费用沿细化方向的收缩

**研究推导，待复核。** 取[小参照事件及壁范数](window.md)的记号。$E\in\mathcal A_j$，以 $j-k$ 层为单位。在半宽 $4h^{1+4\delta}$ 的自由盒中用同一实际报告规则，记概率为 $\mathbb P_*$。下面证明
$$
       \boxed{\qquad M_j\le d^{\rho+c}+d^c M_{j-k}.\qquad}           \tag{1}
$$
各个常数可依赖已经选好的指数，$c>0$ 与访问的实际时刻无关。

## 分出没有近处费用的情形

因读数都非负，[未出现的概率 (2)](stop.md#要估计的事件)及[真实二阶起步 (4)](window.md#壁范数的两个读法)给
$$
     \mathbb P_*(A_{2\delta})
       \le C\sqrt{p(A_{2\delta})}+d^{100}
       \le C(d^{\rho+c_0}+d^{c_0}M_{j-k}).
$$
此处 $A_{2\delta}$ 最多读半宽 $2h^{1+2\delta}$。若 $E$ 发生而 $A_{2\delta}$ 不发生，必有内部 $\sum V_i>b_0$。故
$$
       \mathbb P_*(E)\le C(d^{\rho+c_0}+d^{c_0}M_{j-k})+
             b_0^{-1}\sum_{|i|_\infty\le h^{1+2\delta}}
                                    \mathbb P_*(\mathbf1_E V_i).     \tag{2}
$$
这里是在同一个原格自由盒中作包含。上一页用到的整盒比较始终在全格真律上，未直接换到这个自由图。

## 每个位置只传一次小壁

对固定 $i$，从 $E$ 所读的 $j$ 层表中投掉所用细位置与 $i+B_{2h}$ 相交的全部粗格胞，记剩余表可延拓到 $E$ 的事件为 $G_i$。投掉的格胞数有共同固定上界，$E\subset G_i$。给出最后一次更新的全部细输入，粗字母条件独立且有共同正底。故按[投影到余下末位](../rarity/guard.md#两种可丢弃的坏事件)有
$$
                p(G_i)\le C p(E)\le C d^{\rho-\kappa}.
$$
这只用真实全格。$G_i$ 仍在半宽 $2h^{1+\delta}$ 内，故在自由盒上
$$
                   \mathbb P_*(G_i)\le C d^{(\rho-\kappa)/2}.
                                                                    \tag{3}
$$
投影后不要求 $G_i$ 在 $q$ 上稀有，(3) 也不在 $i$ 的每个外表上分别要求。

按[多壳预测 (2)](../equator/detector.md#参数与结论)在同一自由图上使用 $a_*$ 的阈值，取 $E_i'\in\mathcal A_{j-k}$，所用资料在 $i+B_{h^\delta}$，有
$$
   \mathbb P_*(\mathbf1_E V_i)
       \le \mathbb P_*(E_i'\cap G_i)
                  +C d^{a_*}\mathbb P_*(G_i)+d^{100}.
$$
两事件都支在大壁半宽的一半以内。$G_i$ 不读距 $i$ 小于 $2h$ 的任何细格胞实验。因此可在[外乘子 (3)](../equator/remainder.md#一枚外部乘子)中取内壁半宽 $h^{4\delta}$，外乘子距离取 $h$。

由[小参照下的真实上盖 (1)](window.md#只对一种事件取上确界)，
$$
     \mathbb P_*(E_i'\cap G_i)
         \le C\mathscr L d^{\rho-\kappa}\mathbb P_*(G_i)
                         +C h^{-\alpha(1-4\delta)} M_{j-k}+d^{100}.
$$
关键在于第二项直接乘 $M_{j-k}$，并未再作真实二阶起步。因此 (2) 中的和式由
$$
       C h^{3+6\delta}
            \left[d^{a_*+(\rho-\kappa)/2}
                          +h^{-\alpha(1-4\delta)}M_{j-k}+d^{100}\right]
$$
上盖。$a_*>3\rho/4$，故首项在付位置数后仍是 $O(d^{\rho+c_1})$。第二项中
$$
              \alpha(1-4\delta)-3-6\delta>0 .
$$
按 (2) 取全体 $E$ 的上确界并缩小正幂即得 (1)。这一步先把局部费用换成另一层的字母事件，才在各自壁上估计。该层的上确界可能由完全不同的事件达到。

## 所需的访问长度

取固定整数 $n$ 使 $nc>\rho+2c$。若各步所需的窗口均可用，把 (1) 迭代至 $j-nk$，得
$$
              M_j\le\sum_{i=0}^{n-1}d^{\rho+(i+1)c}+d^{nc}
                                             \le d^{\rho+c/2}.     \tag{4}
$$
这里只用固定倍 $\mathscr L$ 步。$c$ 的选择先由[原先参数](window.md#输入及参数)、[未出现时 (5)](stop.md#两个很近的半径)和本页的两项正幂完成。窗口倍数只改变固定系数和足够晚的门槛，不改变这些幂。

# 未在近处出现局部费用时反复缩小概率

**研究推导，待复核。** 取[实际窗口](window.md)，固定 $E\in\mathcal A_j$。以下在 $j-k$ 层计长度，$E$ 是读中央 $O(h^{1+\delta})$ 内资料及私有数的事件。用该层[加权比较 (1)](../trial/weight.md)的 $\Lambda=B_{8R}$、$I$、$V_i,O,N$。记
$$
        M=M_{j-k}.
$$
每个 $V_i$ 可换为一份平移到 $i$ 的 $E_i'\in\mathcal A_{j-k}$。具体所用的性质为
$$
        p(V_i Z)\le p(\mathbf1_{E_i'} Z)
                               +C d^{a_*}p(Z)+d^{100},               \tag{1}
$$
$0\le Z\le1$ 只读 $i+B_{2h^\delta}$ 以外的真角及不重合的私有数。这是[多道报告壳 (1)–(2)](../equator/detector.md#参数与结论)取阈值幂 $a_*$、参照幂四十、误差幂一百的全格版。$Z$ 可以依赖前一层大量其它位置，并不要求是单只盒。

## 要估计的事件

取 $b_0>0$ 足够小，在 $3\delta/2\le t\le2\delta$ 取
$$
       A_t= E\cap\left\{\sum_{i\in I:\ |i|_\infty\le h^{1+t}}
                                      V_i\le b_0\right\},
       \qquad x_t=p(A_t).
$$
注意 $A_t$ 只读半宽至多 $2h^{1+t}$，包含 $E$ 的私有实验且由同一细表生成 $E$。则对某个共同 $c>0$，
$$
       \boxed{\qquad
            \sqrt{x_{2\delta}}\le d^{\rho+c}+d^c M .
       \qquad}                                                       \tag{2}
$$
这样估计所得的是**真实概率的平方根**，可以再送到一张较大的自由壁上。

## 两个很近的半径

若 $g_\Lambda\le1/2$，则在该表上 $p_\Lambda\le3q_\Lambda$。对共同私有实验 $E$ 积分，得
$$
                  p(E,g_\Lambda\le1/2)\le3q(E)\le3d^{40}.
$$
因此不论如何选取 $3\delta/2\le s<t\le2\delta$，由加权比较、不等式 $A_t\subset A_s$ 及 $b_0$ 的选择，
$$
      x_t\le C d^{40}+ C p(A_s\cap O)
          +C\sum_{i\in I:\ |i|_\infty> h^{1+t}}p(\mathbf1_{A_s}V_i).
                                                                    \tag{3}
$$
这里先在 $A_t$ 上扣去全部 $|i|\le h^{1+t}$ 的费用，再用 $A_s$ 代替剩余各项中的 $A_t$。这样得到一个比例趋于无穷的间隔。半径指数 $s,t$ 都取固定数。

对外圈用[两端估计 (1)](../trial/rate.md)，因 $O$ 在 $B_{2R}$ 外、$2h^{1+s}/R$ 至多是 $d$ 的固定正幂，
$$
       p(A_s\cap O)\le C d^{\rho-3y-3\kappa}x_s
               + C d^{\alpha(y-(1+2\delta)\varepsilon)}\sqrt{x_s}
               +d^{100}.                                           \tag{4}
$$
$\sqrt{x_s}$ 前的幂严格大于 $\rho$。这一步没有把 $A_s$ 放大回整个 $E$。

对余下位置 $i$，先按 (1) 换为 $E_i'$。令 $u=h^{1+(s+t)/2}$，$v=h^{4\delta}$。在 $u$ 壁上用[真实二阶起步 (4)](window.md#壁范数的两个读法)得 $m_u(\mathbf1_{A_s})\le C_{s,t}\sqrt{x_s}+d^{100}$。另一壁用 $m_{v,i}(\mathbf1_{E_i'})\le M$。

因为 $|i|_\infty>h^{1+t}\gg\max(u,v)$，由[两余项相乘 (2)](../equator/remainder.md#互离两盒)及[小参照事件的真概率 (1)](window.md#只对一种事件取上确界)，
$$
 \begin{aligned}
         p(\mathbf1_{A_s}V_i)
            &\le C(\mathscr L^2d^{\rho-\kappa}+d^{a_*})x_s
             +C_{s,t}\left(\frac{uv}{|i|_\infty^2}\right)^\alpha
                                \sqrt{x_s}\,M+ C d^{100}.
 \end{aligned}
$$
只第一项按全部体积计费。第二项中
$$
   \sum_{|i|_\infty>h^{1+t}}
          \left(\frac{uv}{|i|_\infty^2}\right)^\alpha
        \le C h^{(1+t)(3-\alpha)+4\delta\alpha}
        \le C h^{3-\alpha+4\delta\alpha}.
$$
末指数严格负。合 (3)–(4) 有
$$
       x_t\le C_{s,t}\left[
              d^{40}+d^{c_1} x_s+
                (d^{\rho+c_1}+d^{c_1}M)\sqrt{x_s}\right],           \tag{5}
$$
其中 $c_1>0$ **不依赖** $s,t$。取它小于
$$
       \min\{\rho-3y-3\kappa,\ a_*-3y,\
              \alpha(y-(1+2\delta)\varepsilon)-\rho,\
                         \varepsilon(\alpha-3-4\alpha\delta),1\}.
$$
各处的指数余项使用按 $s,t$ 预选的有限大幂。即使 $t-s$ 很小，所需的幂和常数可以增加，$c_1$ 不变。

## 反复使用

用 $2ab\le a^2+b^2$ 处理 (5) 的交叉项，先固定一个等分表，将 $[3\delta/2,2\delta]$ 切成 $n$ 段，$n c_1/3>4$。对每个相邻的 $s,t$，在共同的充分小 $d$ 上有
$$
         \sqrt{x_t}\le d^{c_1/3}
                      (\sqrt{x_s}+d^\rho+M)+d^{10}.
$$
这批调用只用同一个 $\Lambda$、同一份试验的 $V_i$ 和同一个 $M$。从 $\sqrt{x_{3\delta/2}}\le1$ 迭代至 $2\delta$，取 $c<c_1/3$，得 (2)。这里先确定步数，再依最小间隔选单镜到整壁的指数。没有将一个随步数增大的常数拿去决定步数。

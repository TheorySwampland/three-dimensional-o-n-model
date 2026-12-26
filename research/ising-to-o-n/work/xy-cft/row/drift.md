# 活动端的三荷下降和硬删表上的磁损失

**研究推导，待复核。** 取[顺时擦环逐步过程](online.md)的有限图、普通桥与记号。记 $\Pi^q_{yb,xh}$ 为共用一张预算的两条指定配偶复桥，从 $y$ 到 $b$，从 $x$ 到 $h$。联合质量只除以一次真空配分。仍允许任意非负端窗。用 $\mathbb E_b$ 表示第一条普通桥从给定活动点出发、以 $b$ 为终点的归一律，包含逐轮硬删的附加资料。末轮硬删以后的表写作 $q_*$。

## 一条另外的桥

用在活动状态 $(q,y)$ 的两个读数
$$
  M_b(x,h)=\frac{\Pi^q_{yb,xh}(1)}{F_q(y,b)},\qquad
  D_b(x,h)=\frac{C_q(3y-b-x-h)}{2q_y F_q(y,b)}.
$$
完成后取 $M_b(x,h)=F_{q_*}(x,h)$。在第 $i$ 轮用下标 $i$。则
$$
 \boxed{\quad
  0\le M_{b,i}\le F_{q_i}(x,h),\qquad
  M_{b,i}-\mathbb E_b[M_{b,i+1}\mid\mathcal F_i]=D_{b,i}.
 \quad}                                                           \tag{1}
$$
这里 $x,h$ 在相邻两轮保持相同。右边是活动点的同号三荷。特别在 $y=x$ 为点时，$D_b=M_b$，因为下一轮 $q'_y=0$。

上界由先读 $y\to b$、再在余表上用 Ginibre 得到。将下一轮的 $M_b$ 代入[转移](online.md#一步读到最后离开)，若接边则下一轮分母 $F_{q'}(z,b)$ 直接消去；若完成则保留第二条桥 $x\to h$。按 $\mathcal E_y$ 的规则，接边以后的第一条桥和整条第二桥都避开 $y$。于是取差后精确留下
$$
          F_q(y,b)D_b(x,h)=
          \Pi^q_{yb,xh}\{x\to h\ \text{访问 }y\}.                 \tag{2}
$$
等式中三荷系数可从[钉点全访 (3)](../../non-gaussianity/reconnect/pin.md#不读根点的配对)直接核对。第一条必访 $y$，两条指定实色桥改为复桥乘四，$\kappa=1$ 给系数 $4/(2^2\cdot 2!)=1/2$。四枚外腿中已有一枚在 $y$，钉住方向后只余三枚负腿，连同四腿的原半径因子得 $C_q(3y-b-x-h)/q_y$。同点的标签分别保留。

累加 (1)，由同一逐段展开，
$$
 \begin{aligned}
 F_q(y,b)\,\mathbb E_b\sum_i D_{b,i}(x,h)
  &=\Pi^q_{yb,xh}\big\{\operatorname{LE}(\omega_{yb})
                                  \cap\omega_{xh}\ne\varnothing\big\}\\
  &=\tfrac12 C_q(y+b-x-h)
       -\Pi^q_{yh,xb}\big\{\operatorname{LE}(\omega_{yh})
                                  \cap\omega_{xb}=\varnothing\big\}/2\\
  &\hspace{8mm}
       -\Pi^q_{yx,hb}\big\{\operatorname{LE}(\omega_{yx})
                                  \cap\omega_{hb}=\varnothing\big\}/2 .
 \end{aligned}                                                     \tag{3}
$$
第一行等于在硬删中首次不再允许第二条桥的位置的总质量。为得第二行，按[擦环换尾](../../loop/erasure.md#擦环换尾)将第一条擦环路碰到第二条的最早点取出，在两条实际步列各自最后一次经过该点后交换尾部。步权、所有顶点的总到达次数、时间单纯形及最后的真空比均不变。逆向检查时原擦环前缀仍保留，第二条新路仍避开更早的点，故该变换为对合。由此相交质量等于配偶 $yh,xb$ 时的相交质量。先反读第二条普通桥再换尾，也等于配偶 $yx,hb$ 时的相交质量。两种配偶总质量之和是该处的四点。全程只用一条擦环路和一条普通路。

## 在任一轮给出其余的总代价

设 $K_{yb,xh}=F_q(y,b)F_q(x,h)$，$A_{yb,xh}=\Pi^q_{yb,xh}(1)$。有
$$
 0\le K_{yb,xh}-A_{yb,xh}
           \le2\min(K_{yh,xb},K_{yx,hb}).                         \tag{4}
$$
例如在[差方向开迹交换 (3)](../../large-charge/dipole.md#输入和交换)取两表 $y-b,x-h$，差方向从 $y$ 只可能到 $b$ 或 $x$，于是
$$
     K_{yb,xh}\le C_q(y+x-b-h)+K_{yh,xb}
          = A_{yb,xh}+A_{yh,xb}+K_{yh,xb}.
$$
用 $A_{yh,xb}\le K_{yh,xb}$ 即得一侧，反读探针给另一侧。也见[双副本 (3)](../../switch/identity.md#四个外腿)。这些计算先逐端点再平均。

由 (3) 的相交量亦至多为每一项 $A_{yh,xb},A_{yx,hb}$，结合 (4)，对任意活动停轮 $\tau$ 在当前 $(q,y)$ 有
$$
 \boxed{\quad
  \mathbb E_b\!\left[F_q(x,h)-F_{q_*}(x,h)\mid\mathcal F_\tau\right]
      \le 3\frac{F_q(y,h)}{F_q(y,b)}\,F_q(x,b).
 \quad}                                                           \tag{5}
$$
同时在 (5) 只保留 $\mathbb E_b\sum_{i\ge\tau}D_{b,i}$ 时可把三改为一。$x,h$ 可在停止时依照以前全部资料选择。若 $x$ 为点，在余下擦环路命中 $x$ 时 $F_{q_*}(x,h)=0$，于是命中概率乘 $F_q(x,h)$ 也满足右界。这里不要求 $F_q(y,b)$ 有绝对下界。用到的是当前状态的一个单行比，没有添加第三条桥后的同号行比。

还可把全部轮次中任意一类低比事件 $A_i\in\mathcal F_i$ 选出来，假定在其上 $R_i=F_{q_i}(y_i,h)/F_{q_i}(y_i,b)\le\eta$。取 $\tau$ 为首次 $A_i$，在其上选 $x$。即有
$$
   \mathbb E_b\sum_{i:\, A_i}D_{b,i}(x,h)
           \le \eta\,\mathbb E_b[\mathbf1_{\tau<\infty} F_{q_\tau}(x,b)].
$$
这用同一探针起点计全部所选轮次。不能从此直接改为在看完整条路后再选 $x$。

## 整份磁矩

沿用[删时全表](loss.md)中两张标签表 $I,J$，$P=I-J$。对任意初始表 $q$ 及任意依赖全部资料的 $q_*\le p\le q$，有
$$
 \boxed{\begin{aligned}
  0&\le F_q(y,b)\,\mathbb E_b[C_q(P)-C_p(P)]\\
   &\le\tfrac32\sum_{j\in J,\ x\in I}
                 C_q(y+b-x-j)\,C_q(P-x+j).
 \end{aligned}}                                                    \tag{6}
$$
先降到 $p=q_*$。将只扣完整普通桥时间时的差用[删时 (1)](loss.md#保留同号两枚远腿)处理，得右边系数一。由原证明，对初始 $q$ 同样成立，外腿因子按标签保留即可。其余差在每个指定配偶上等于至少一条新桥碰到第一条的擦环路的质量。确实，逐轮硬删后的末图重算正等于这些新桥共同避开擦环路的那部分联合测度，如 (2) 的展开。按碰到的桥 $x,j$ 作并界，先读它与原桥，余桥用 Ginibre 放大到初始图的 $C_q(P-x+j)$，再用 (3) 的上界。得到其余的 $1/2$。

还有 (5) 的任意阶形式，
$$
    \mathbb E_b[C_q(P)-C_p(P)]
      \le 3\sum_{j\in J,\ x\in I}\frac{F_q(y,j)}{F_q(y,b)}
                                  F_q(x,b)\,C_q(P-x+j).           \tag{7}
$$
事实上，差方向从 $y$ 出发可到 $b$ 或某个 $x$，有
$$
    C_q(P)F_q(y,b)
       \le C_q(P+y-b)+\sum_{x\in I} F_q(x,b) C_q(P-x+y).
$$
第一项中 $y,b$ 互配的部分等于只扣完整普通桥时间时的保留质量；其余按 $y$ 配到 $j$、$b$ 配到 $x$ 分类，先读这两路并用 Ginibre。第二项按 $y$ 配到 $j$ 作同样处理。最后对硬删中多出的损失用 (3) 的相交量至多 $K_{yj,xb}$ 即可。由此得到三份相同的和。也可以把整张 $P$ 反号后使用。

因此[相遇长段](entry.md#远桥的一个命中事件)中的 (3)、(4) 对全部擦环表也成立，仍可按每个方向读，沿途以 (6) 换掉原来的删时 (1)，行比由[擦环停轮](online.md#保留附加资料换端)给出。此处 (3) 的时间仍是实际普通路径的时间。无须按硬删轮数作并界，也未对附加根闭迹的总耗时作同样断言。

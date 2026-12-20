# 镜面折叠下界中的发散因子

取三维最近邻零场铁磁 XY 的自由态，固定 $\beta_\chi\le\beta\le\beta_m$。用 $G(x)$ 表示点积二点，记
$$
   g(n)=G(ne_1),\qquad Y_n=\sum_{k=1}^n k g(k),\quad
   X_n=\sum_{Q_n}G,\qquad B_n=\sum_{Q_n}G^2 .
$$
本页的 $Y_n$ 按[反射下界](../os/reflection.md)是轴上加权和，**不是**荷二二点和。以下为研究证明，待复核。

## 定理

在上述每个固定温度，
$$
 \boxed{\qquad n g(n)Y_n\longrightarrow\infty .\qquad}                \tag{1}
$$
相对[原镜面不等式](../sector/fold.md#二点函数与平方泡图的直接推论)给出的正下界，这里在所有半径上都有发散的改进，不需要预设幂律、正则变化或 Wick 分解。证明在首次失败处保留下一条远腿。靠近导致失败的镜面时，由备用的独立折叠得到一个对起点平均以后才平移不变的链端。

## 首次失败时保留剩余图

取整数 $N$。在 $Q_N$ 的六个镜面各取三份独立的[折叠参数](../sector/fold.md#有限图的折叠参数)，总共十八份。参数记作 $t^a$，在所用面的对面、面上及大盒外置零。只需保留 $Q_N$ 内参数的联合律，均由有限反射盒取弱极限。写 $T=\prod_a t^a$，$T^{(-a)}=\prod_{j\ne a}t^j$。每份均满足
$$
 \begin{aligned}
    \mathbb E(1-t^a_v)&=g(2d(v))\qquad(v\in Q_N),\\
    \mathbb E F_{t^a}(z,w)&\le G(z-w)-G(z-\theta w),
 \end{aligned}                                                       \tag{2}
$$
其中 $d$ 是到该面的距离，$\theta$ 是相应反射，第二行用于同一侧的 $z,w\in Q_N$。这里 $F_U(z,w)=\sqrt{U_zU_w}\,G_{J_U}(z,w)$，$J_U$ 的边强度为 $\beta\sqrt{U_zU_w}$。

取从原点到 $b$ 的普通链，$b$ 在盒外，沿各次访问作概率 $T_v$ 的生存试验。除起点失败外，首个失败有入边 $x\to v$，$x\in Q_{N-1}$。在该步出发前的整段连同 $x$ 的停留时间记为 $\gamma$，令 $p=p(\gamma)$ 为其剩余半径。按[带参数 Simon 证明 (6)–(7)](../sector/fold.md#带参数的-simon-判据)，各次失败因子上界为 $\sum_a(1-t^a_v)$。对其中的第 $a$ 项，前段的逐次生存概率只保留 $U=T^{(-a)}$。原始带时间步列权乘上这份生存积，至多为 $J_U$ 下的步列权乘 $\sqrt{U_0 U_x}$。此不等式在给定步列和标记时逐项成立。原图后段的因子仍可取
$$
                     p_v G^p(v,b)/G(b).
$$
其中 $G^p$ 在**原格**上按原来的前段时间削弱，不带 $U$。两种步列权的相对时间标记相同，因而绝对时间及 $p$ 也相同。先固定 $N$ 再让 $b$ 远去，因 $G^p(v,b)\le G(v-b)$，上述比值有一致上界，极限为
$$
                    L_v(\gamma)=p_v\lambda_v(p)\le1 .
$$
这里 $\lambda$ 是[固定处削弱后的长腿系数](../embedding/association/last-exit.md)。上述计算可以先穷竭有限自由盒再做，前段受有限图 $J_U$ 的有限总质量支配，且只改有限支撑。于是
$$
 1\le 18g(2N)+
  \frac{\beta}{2}\sum_a\sum_{x\in Q_{N-1}}\sum_{v\sim x}
    g(2d(v))\,\mathbb E\left[
       \sqrt{U_0U_x}\,G_{J_U}(0,x)
          \mathbb E^{J_U}_{0x} L_v(\gamma)\right] .                   \tag{3}
$$
$\mathbb E^{J_U}_{0x}$ 取从零到 $x$ 的普通带时间桥，若二点为零令整个乘积为零。$t^a$ 已独立平均掉。

## 反设和两种位置

反设沿某列 $n g(n)Y_n$ 有界，取 $N=8n$。因 $g$ 递减，
$$
            Y_N\le C Y_n,\qquad N g(n)Y_N\le C.                      \tag{4}
$$
固定一项 $a$，用对称性把相应面取为 $x_1=N$，固定 $v=x+e$ 的单位向量 $e$。记 $k=N-x_1$。

先管 $x_1\le N/2$ 的点。此处 $g(2d(v))\le g(n)$。在 (3) 的逐项生存估计中可以直接丢掉**全部**前段生存概率，保留后段因子。这时上界为
$$
               g(n)\sum_{x\in Q_N}G(x)\mathbb E_{0x}L_{x+e} .
$$
对原图上的桥反读固定长度的前缀，局部极限是普通单臂。$L_{x+e}$ 随前缀增长不增，因真空二点随削弱下降。故
$\mathbb E_{0x}L_{x+e}=o(1)$ 由[最后离盒 (1)](../embedding/association/last-exit.md#结论)成立。这里先只取反读的固定步数并令 $|x|\to\infty$，再增加步数，留出的 $\lambda_e$ 下降到整条臂的 $\Lambda_e=0$。普通链的绝对时间密度对反向不变。因 $X_N\le C N Y_N$、$g(n)\to0$，这些点的总代价趋零。

## 靠近镜面的链端

写 $\mathcal S=\{x\in Q_{N-1}:x_1>N/2\}$，令 $w_k=g(2|k-e_1'|)$，其中 $e_1'$ 是 $e$ 的第一坐标。考虑选择 $x\in\mathcal S$ 和 $U$ 的有限测度
$$
           d\nu_n=w_k\,d\Pr(U)
$$
并对 $x$ 取计数。平移 $x$ 至零，图为 $J_U$，目标为 $b=-x$。在未平移记号下令
$$
                m_n=\sum_{x\in\mathcal S} w_k\mathbb E G_{J_U}(x,0).
$$
这里已舍去 (3) 的端点平方根。以下证 $m_n$ 有界，且若它在一列上有正下界，就满足[平均远腿 (1)](average.md#条件)。

对每个固定移位 $l$ 有
$$
      \mathbb E G_{J_U}(x+l,0)
                    \le C_l\,\frac{k+1}{N}\,g(n)
                     \qquad (x\in\mathcal S).                       \tag{5}
$$
事实上，用[逐点删链 (5)](../infrared/scale.md)在两端各走一步，舍去真空比和其后削弱，有
$$
  G_{J_U}(z,0)\le
         C_\beta\sum_{i\sim z,j\sim0} F_U(i,j)
$$
对相距至少三的点成立。$F_U$ 可放大到任一份尚保留的折叠参数。取同一面的其中一份用 (2)，对镜像差用[轴向逐格界](../sector/fold.md#二点函数与平方泡图的直接推论)。两距离的第一坐标至少 $N/2-O_l(1)$，相差至多 $2(k+|l|+1)$，故得 (5)。若走出 $Q_N$，对应项为零。因
$\sum_{k\le N}(k+1)w_k\le C Y_N$，(4)、(5) 及每层点数上界 $C N^2$ 给 $m_n\le C$。

把 $x$ 换为 $x+l$ 时，在求和中重新编号。切向边界的固定厚度条带每层仅 $O_l(N)$ 点，故损失 $O_l(1/N)$。靠致停面固定厚度的条带损失 $O_l(Ng(n))=o(1)$，因 $Y_n\to\infty$。另一端 $k=N/2+O_l(1)$ 的条带损失 $O_l(N^2 g(n)^2)=o(1)$。在内部共同的点上，由 $w_k$ 最终不增，移指标的代价至多
$$
 C_l N g(n)\big(1+\sum_{k\le N}w_k\big)=o(1),
$$
因为括号为 $o(Y_N)$，对固定高度切开再用 $w_k\le g(k)$ 于 $k\ge2$ 即可。这证明平移后的总质量是 $m_n+o(1)$。

还须验证任一固定局部位置 $x+l'$ 的 $1-U_{x+l'}$ 在该远腿质量下趋零。把它拆成各折叠的缺额和。对每个缺额，证明 (5) 时可**另取同一面的另一份**未用参数。由独立性，缺额另给到其所属镜面距离两倍的轴向二点。去掉固定厚度的各面条带代价已证趋零，余处这个二点可取一致小量，故所求积分是 $o(1)$。由 $1-\sqrt{st}\le(1-s)+(1-t)$ 得所有局部边的条件。这完成了[平均远腿](average.md)两个输入的验证。

若 $m_n\to0$，所求的 (3) 中相应一项直接趋零。否则在 $m_n$ 有正下界的任一子列上，按 $w_k G_{J_U}(x,0)$ 抽图和位置，反读桥的任意固定带时间前缀都趋于普通单臂。以同一前缀单调上界 $L_{x+e}$，再用[最后离盒](../embedding/association/last-exit.md)，得平均的 $L_{x+e}$ 趋零。故 (3) 的近面部分也趋零，矛盾。这证明了 (1)。

## 直接推论

因 $Y_n^2-Y_{n-1}^2\ge n g(n)Y_n$，由 Cesàro 平均及[二进核的平方估计](../os/reflection.md#易感率和平方泡图)，有
$$
        \frac{Y_n}{\sqrt n}\to\infty,\qquad
        \frac{B_n}{\log n}\to\infty,\qquad
        \frac{X_n Y_n}{n^2}\to\infty .
$$
这里 $Y_{2^j}^2/2^j$ 对 $j\le m$ 求和至多为 $C B_{2^m}$，最后一个结论用 $X_n\ge c n^3g(n)$。再用 $Y_n\lesssim\sqrt{n\max_{l\le n} X_l^2/l^3}$ 和 $Y_n\le C\sqrt{X_n}$ 得
$$
      \frac{X_n^2}{n^3}\max_{l\le n}\frac{X_l^2}{l^3}\to\infty,
                    \qquad X_n/n^{4/3}\to\infty .
$$
这些下界未给出固定幂次的增益。

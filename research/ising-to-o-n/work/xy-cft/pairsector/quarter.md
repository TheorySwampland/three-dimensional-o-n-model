# 只有二阶矩时的分裂真空读数

**条件推导，待复核。** 本页和[还原](return.md)在[无权应力响应](linearward.md)上只对**原场**的真空及伴随真空要求二阶矩随缩放多项式增长。分裂后的乘积真空上没有先验二阶矩。仍能读出逐个有限径向能带的系数，并由它们判零。

## 输入

取[固定场的单态空间和分裂闭图](variation.md#分裂后的同一张图)。本页将所需性质单列如下。

* 普通磁对 $B(f,g)$、一阶符号 $X(f,g)$ 及其任意有限线性组合，在两只相隔正距的水平盘内各有[共同闭图](variation.md#从形式取得闭图及两盘支撑)。测试为紧支于两盘发展的实时间窗，可限于同一指数 $0<\beta<1$ 的 Gevrey 窗，即导数界用 $C^{n+1}(n!)^{1/\beta}$。各列图从属于两盘的对角内部群不动代数在单态空间 $\mathcal L$ 上的限制。共同列在给定线性组合下的图向量落入对应的单列图，扩大容纳窗的紧集时允许图扩张。
* [提升及分裂](variation.md#分裂后的同一张图)后，任意两槽可分别选窗，每份列图从属于 $\mathcal R(D_1)\bar\otimes\mathcal R(D_2)$，在对角内部群下不变。两槽能独立作实时间和空间平移及正伸缩，作用按[双份律 (5)](fractional.md#局部闭图及独立共形作用)，即 $X$ 的权导数项是 $m$ 乘普通磁对的相应项。分裂时先移动两个窗到相隔正距的盘，选取不影响图。合回物理表示时得到相应的原场图。
* 原场列算子 $A$ 满足
  $$
        A_i\Omega=\chi(F_i),\qquad
          A^*(e_i\otimes\Omega)=\chi(F_i^\dagger).                  \tag{1}
  $$
  这里 $F_i$ 含有限个系数、窗和 $X,B$ 标签，$\chi$ 按[一阶和零阶真空列](column.md#真空上的向量)分别取值。每一固定的两盘紧内支撑上，两列均只付测试的有限阶光滑半范数。对 $\chi$ 只须此估计，及其与纯应力外词的配对是所给响应。

[双端充分条件](return.md#一个仍待取得的输入)保证这些性质。以下推导还说明了作用域可以放宽到何处。

## 乘积真空的尾界

记 $M$ 为单位盘代数，$o=\Omega\otimes\Omega$。将第一盘置于单位盘，第二盘置于其外，均留正余量。给定分裂列算子 $\widehat A$，在输入及输出直和空间置
$$
    P_N=\mathbf1_{\{|\widehat A|>N\}},\quad
    Q_N=\mathbf1_{\{|\widehat A^*|>N\}},\qquad N\ge2.
$$
则任意 $\epsilon>0$ 都有
$$
       \boxed{\quad \|P_N o\|+
                \sum_i\|Q_N(e_i\otimes o)\|
                                 \le C_\epsilon N^{-1+\epsilon}.\quad}       \tag{2}
$$
对两槽平移到任意位置仍然相同。对固定长度的列、固定紧支和光滑有界窗族常数一致。

确实用[有限比例的消去 (1)](split.md#一条带任意高次余量的公式)，令 $\omega_s$ 由内盘按长度 $s$ 缩小再与外盘相乘。按分裂图的独立运动及 (1)，
$$
       \omega_s(P_N)+\sum_i\omega_s((Q_N)_{ii})
                                     \le C N^{-2}s^{-b} .
$$
第一槽测试换成 $s^{h-3}f(\cdot/s)$，另允许一份 $m\log s$ 乘同样变换的普通项，所以 $b$ 有限。取 $s=N^{-\eta}/2$，使 $\eta b<2\epsilon$，再取消去阶数 $L>2/\eta$ 即得 (2)。

写 $A_N=\widehat A(1-P_N)$，以后没有歧义时只记其一枚分量 $A_{i,N}$ 为 $A_N$。则
$$
      \|A_N\|\le N,\qquad
            \|A_N o\|+\|A_N^*o\|\le C_\epsilon N^\epsilon .        \tag{3}
$$
第一项真空范数用 (2) 对输入的尾积分，第二项按极分解用输出的尾积分。对 $N\le R\le 2N$ 令 $W=A_R-A_N$。设 $\mathcal B$ 是包含本列的局部张量代数，对任意 $Y\in\mathcal B'$ 有
$$
           |\langle o,Y W o\rangle|
                       \le C_\epsilon\|Y\|N^{-1+2\epsilon}.          \tag{4}
$$
因 $W$ 在输入 $P_N$ 和输出 $Q_N$ 之间，中间的算子范数至多 $2N$，$Y$ 按对角作用与输出投影交换。故
$$
              \varphi_A(Y)=\lim_{N\to\infty}\langle o,Y A_N o\rangle
                                                                    \tag{5}
$$
为 $\mathcal B'$ 上的正规泛函，误差仍受 (4) 控制，取 $0<\epsilon<1/2$。

## 线性关系

共同图中的第 $i$ 项可另取它自己的单列闭图 $\widehat T$。更一般地，令 $a$ 为固定行向量，$\widehat T$ 扩张 $a\widehat A$，设 $\widehat T$ 也有上述真空估计。则
$$
       W=a A_N-T_N,\qquad
       \|W o\|+\|W^*o\|\le C_\epsilon N^\epsilon,\qquad
       |\langle o,Y W o\rangle|
                        \le C_\epsilon\|Y\| N^{-1/2+2\epsilon}.    \tag{6}
$$
确实以 $P'_N,Q'_N$ 记 $\widehat T$ 的投影，有
$W=\widehat T(P'_N-P_N)$，因两份低段像都在 $\widehat T$ 的域内。输出 $1-Q'_{\sqrt N}$ 时，$\widehat T$ 至多付 $\sqrt N$，输入差在 $o$ 上至多付 $C_\epsilon N^{-1+\epsilon}$。输出 $Q'_{\sqrt N}$ 时，左端用 (2)，右端用 (3)。这得 (6)。因而 (5) 对所有测试线性，扩大支撑时在共同对易代数上不变。

## 四分之一模幂的有限能带

以下 $\mathcal B=M\bar\otimes M$ 或 $M\bar\otimes M'$，也可对两槽分别作平移、正伸缩。写 $\mathcal J=\Delta_{\mathcal B}^{1/4}$，$\mathcal D=D\otimes1+1\otimes D$，$\mathcal E_L=\mathbf1_{[0,L]}(\mathcal D)$。平移、伸缩盘时同时搬动对应的 $D$。设 $W=W_N\in\mathcal B$ 满足对某 $c>0$ 和每个 $\epsilon>0$，
$$
       \|W o\|+\|W^*o\|\le C_\epsilon N^\epsilon,\qquad
       |\langle o,Y W o\rangle|\le C\|Y\|N^{-c}\quad(Y\in\mathcal B').
                                                                    \tag{7}
$$
上文两类差均符合。则存在 $b,c_1>0$ 使
$$
      \boxed{\qquad
        \|\mathcal E_{b\sqrt{\log N}}\,\mathcal J W o\|
                                     \le C N^{-c_1} .
             \qquad}                                                \tag{8}
$$

记 $u=\mathcal J W o$，则 $\|u\|^2\le\|Wo\|\|W^*o\|$。令 $y=\mathcal J^{-1}Y^*o$，$Y_s$ 为将 $Y$ 的各槽移离 $\mathcal B$ 的伸缩，$s\ge0$，即外区乘 $e^s$，内区乘 $e^{-s}$。由[两个有界端 (2)](../copy/ope.md#两个有界端)，
$$
                 \langle o,Y_s W o\rangle
                          =\langle y,e^{-s\mathcal D}u\rangle .    \tag{9}
$$
先对简单张量再用正常性，或按 Tomita 图的两槽强收敛。给定 $L\ge2$ 及任意单位 $v\in\mathcal E_{L/4}$，可取 $Y$ 使
$$
                 \mathcal E_L y=v,\qquad \|Y\|\le e^{C_0 L^2}.
$$
用[一盘读数 (1)](../copy/frame.md#结论)在各槽各做到 $L$，外区通过盘模共轭取得同一读数下盖。这里盘模共轭保持径向能带，见[物理反演](../fixed/inversion.md)与[盘模量](../fixed/group.md#全部物理荷上的盘模量)。按本征基张量相加，所用的[秩](../copy/purity.md#结论)吸收到 $C_0$ 中。

在 (9) 中取 $s=A L$，用 (7) 并估计 $y$ 高于 $L$ 的部分。对 $v$ 取上确界，得到
$$
      \|\mathcal E_{L/4}u\|
           \le e^{(C_0+A/4)L^2}
                      (C N^{-c}+C_\epsilon N^\epsilon e^{-A L^2}).
$$
先取 $A>4(C_0+1)$，再取 $L=4b\sqrt{\log N}$，其中 $b$ 足够小，再选 $\epsilon$ 足够小，即得 (8)。

所以对任意 $l<\infty$，极限
$$
          u_{\le l}(A)=\lim_{N\to\infty}
                           \mathcal E_l\mathcal J A_N o            \tag{10}
$$
存在，各截断相容。事实上从 $N$ 起把 $R/N$ 至多为二的相邻差求和，只要 $l\le b\sqrt{\log N}$，余量为 $O(N^{-c_1})$。由 (6) 和 (8)，(10) 保持全部线性组合及图扩张的关系。常数在第一节所用的有界窗族上一致。固定 $l$ 的读数因而是测试的连续多线性型，可先在固定紧支及固定导数基数上判断有界性。即使只用 Gevrey 窗，在同一紧支上也有有限阶光滑半范数上盖，因为 (1) 及其缩放只使用有限个半范数。对每一槽归一这些半范数，(2)–(10) 给共同界。

# 整格势与根梯度在同一个 Banach 空间中的谱展开

**研究推导，待复核。** 用[逐共形场的任意幂](radial.md)、[真实梯度响应](../modulus/letter.md)及[每个格胞势的谱](../modulus/packet.md)。只取同一共形不动场 $P$ 的固定字母律 $q$。本页将预测中的层权同时用于全部格胞位移，在一个固定的商范数中保留整格势的谱尾。对单个梯度的 $L^1$ 测量，已有[任意有限矩的三次方尾](../modulus/moment.md)。

## 空间与结论

任选 $1<a<2$、$\sigma>3$、$1<p<\infty$。把实际通道的 $b$ 选得充分大，$b$ 的门槛可依赖 $a,\sigma,p$。有一组权 $V_k\ge1$，$\sup_k\|V_k\|_p\le2$，以及某个固定 $A$，使
$$
     \mathcal B=\left\{F:\|F\|_{\mathcal B}=
       \inf_{F=\sum F_k}\sum_{k\ge0}2^{\sigma k}
                    \left(E_q[V_k|F_k|^a]\right)^{1/a}<\infty\right\},
       \qquad \operatorname{supp}F_k\subset B_{A2^k}.               \tag{1}
$$
这里以 $L^a(q)$ 等式取下确界。权可取内部带符号置换和立方群 $B$ 不变。记 $\mathcal B^B$ 为不变子空间。给定任意 $s>1,\eta>0$，预先选 $a<s$、$p$ 充分大使 $ap/(p-1)\le s$，再选 $3<\sigma\le3+\eta$。则有
$$
      \|F\|_{\mathcal B}\le C\sum_{r\ge0}(1+r)^{3+\eta}\|H_r\|_s
               \quad\left(F=\sum_r H_r,\,
                           \operatorname{supp}H_r\subset B_r\right).
                                                                    \tag{2}
$$
这是按半径归入最小可用层，再用 Hölder。

写 $\mathcal P=\sum_{e\in J_b}\mathcal L\tau_e$，$\partial$ 为全部平移势的单点改字差，[定义见 (1)–(3)](../modulus/letter.md#梯度和反向条件期望)。在 (1) 的同一空间有下列结果。

* $\mathcal P$ 有界，保留 $\mathcal B^B$。$\partial:\mathcal B\to L^a(q)^{\mathcal L_{\rm alph}}$ 连续，$\mathcal L_{\rm alph}$ 表字母集。$\ker\partial$ 在 $\mathcal P$ 下不变。
* 用[实际球能量读数及右提升](../modulus/packet.md#结论) $J_\lambda,U_\lambda$，置 $\gamma_\lambda=b^{3-\lambda}$。存在 $\epsilon>0$，使
  $$
   \boxed{\quad
      \left\|\mathcal P^t F-
             \sum_{\lambda\le3}\gamma_\lambda^t U_\lambda J_\lambda F
                                             \right\|_{\mathcal B}
                 \le C e^{-\epsilon t}\|F\|_{\mathcal B}
                               \qquad(F\in\mathcal B^B).
         \quad}                                                    \tag{3}
  $$
  $U_\lambda$ 的像包含在 $\mathcal B^B$。这里 $\lambda$ 只取 $B$ 不变能量，含常数。
* 在 $\partial\mathcal B^B$ 上取商范数 $\|h\|_{\partial}=\inf_{\partial F=h}\|F\|_{\mathcal B}$，得 Banach 空间。$Lh=\partial\mathcal P F$ 在此空间有相同的谱展开及指数余项，上式各投影均取诱导投影。低层的像为 $\partial U_\lambda\mathcal E_\lambda$，允许为零。特别一的谱投影半单，去掉后 $1-L$ 在其余空间有有界逆。这里允许不稳定的 $\gamma_\lambda>1$，其逆因子直接用 $(1-\gamma_\lambda)^{-1}$。

## 随位移取一条真实链

给定 $e\in J_b$，从细表 $A$ 先按 $\tau_{-e}$ 改坐标，再按原通道生成 $Y$。记这份联合律为 $P_e$。按 $\tau_e F(A)=F((A_{i+e})_i)$ 的约定，有
$$
            E_{P_e}[F(A)\mid Y]=\mathcal L\tau_e F(Y).
$$
两份边缘仍分别为 $q$。对任意确定的连续多步位移 $e_1,\ldots,e_t$，以各自 $P_e$ 的前向核逐步生成整链。在最细格中，第 $i$ 层格胞的原点相对于不移位的位置偏差至多
$$
                   \sum_{l=1}^i b^{l-1}(b-1)/2=(b^i-1)/2
$$
个细格距，逐坐标计。因此各层的原点格胞仍包含同一物理中心。每个被使用的位移只改变分块所取的原点，粗格胞仍由各自不交的细格胞组成。用[逐场径向传递](radial.md#应用于见证区间)时，只需固定增大所忘的中心邻居数和外包球常数，故 [S40 (5)](predict.md#乘积中保留每个半径所覆盖的层数) 的任意 $s_0>0$ 上界对这些链一致。有限深重启时，原来理想表取在最细输入前面的各层，后续确定移位用同一份连续场，有限柱极限仍是这里的真实链。

## 同一组权处理全部位移

用 [S40](predict.md#两份输出条件律和一份权) 的 $r_k=A2^k$、$d=\lfloor\log_2 b\rfloor-4$，沿用其中 $Z_l,\mathscr D_l$。对每个 $P_e$ 以本次粗格胞的实际细输入作 $Z_l$，得 $D_{l,e}$。其及有限半径近似的均值估计相同。取
$$
     h_{l,e}(U)=\tfrac12\left(D_{l,e}^{a-1}
            +\min\{1,E[U D_{l,e}^{a-1}\mid\mathscr D_l]\}\right).
$$
仍有统一的局部小量，因为 $a-1>0$ 且 $U$ 的 $p$ 阶范数至多四。若 $G_e=E_{P_e}[F\mid Y]$，用 $U$ 加权的条件平均 $P_l^U$，则
$$
              E[U|G_e-P_l^U G_e|^a]
                  \le C_a E_{P_e}[|F|^a U h_{l,e}(U)] .           \tag{4}
$$
在给定 $\mathscr D_l$ 后使用同权的两次独立补样和 Jensen。有号测度的 Hölder 给出
$$
           |\mu_y F-\mu_z F|^a
                \le [2(D_{l,e}(y)+D_{l,e}(z))]^{a-1}
                         (\mu_y|F|^a+\mu_z|F|^a).
$$
其余同 [S40 (6)](predict.md#两份输出条件律和一份权)。

在权的递推中取 $D=a\sigma+1$，$s_0>pD$，将[原递推 (7)](predict.md#逆向定义半径权)换为
$$
    V_k^{\rm new}=1+\theta b^{-3}\sum_{e\in J_b}
          E_{P_e}\left[
          U_{k_0}+\sum_{i\ge0}2^{D i}
                       h_{k_0+i,e}(U_{k_0+i})\, U_{k_0+i}
                      \ \middle|\ A\right],
       \qquad U_l=V_l+V_{l+1},\quad k_0=(k-d)_+ .
$$
从全一开始，保持群不变且非降。展开路径时对每条确定位移链用同一覆盖估计，因而 $\sum_i a_i\le d M$ 的[路径不等式 (9)](predict.md#逆向定义半径权)不动，额外的 $b^{-3}$ 正好对每步位移作平均。取足够小的 $\theta$，与 $b$ 无关，再把 $A$ 取得充分大，即得 (1) 的权。乘以 $b^{-3}$ 的运算是在权上进行，势上仍按整格求和。

给定一项 $F_k$，即使作任一列出的位移，$l\ge k_0$ 时仍只读 $Z_l$。相应的 $G_e$ 都用 $P_l^{U_l}$ 分解成首项和相邻差，最后对 $e$ 取平均。先用 Jensen 去掉位移平均，在每一项用 (4)。对半径的和作 Hölder，权为 $2^{i}$，共轭项 $\sum_{i\ge0}2^{-i/(a-1)}$ 有限。按[S40 的相邻差](predict.md#各支撑的投影差)得到
$$
      \|b^{-3}\mathcal P F_k\|_{\mathcal B}
            \le C 2^{\sigma(k-d)_+}(E[V_k |F_k|^a])^{1/a}.         \tag{5}
$$
$C$ 与 $b$ 无关。$k\ge d$ 时恢复 $b^3$，相对于 (1) 中这一项的费用至多 $C' b^{3-\sigma}$。这证明有界性。选 $b$ 足够大使两倍该数至多 $1/2$。因此存在固定的有限维柱空间 $D_0$，使每个单位球中 $F\in\mathcal B^B$ 都有
$$
        \mathcal P F=\mathcal P H+W,\qquad
           H\in D_0,\quad \|H\|_a\le2,\quad
           W\in\mathcal B^B,\quad \|W\|_{\mathcal B}\le1/2 .          \tag{6}
$$
只须在分解费用至多二时对每项作群平均，以 $k<d$ 的和为 $H$。取 $D_0$ 为相应固定半径的不变柱空间。

## 在 Banach 范数中取余项

每个 $J_\lambda$ 在 $\mathcal B$ 上连续。由[三次方层权的读数](../modulus/moment.md#单个有限矩和三次方以上的势尾)，支在 $B_r$ 的柱项上费用至多 $C(1+r)^\lambda\|F\|_a$。分解无关性也由该处的有限盒条件投影给出，或先在 $B_R$ 上条件平均，半径大于 $R$ 的项在投影前后都以各自的原半径幂上盖，再令 $R\to\infty$。$\mathcal P$ 保持群不变性，低层读数的转移 $J_\lambda\mathcal P=\gamma_\lambda J_\lambda$ 由柱稠密成立。

$U_\lambda$ 属于[全部有限矩的层权空间](../relative/variation.md#整格势在所有有限矩的谱尾)。由 (2)，这个空间连续嵌入 $\mathcal B$，同一证明也允许 $s=ap/(p-1)$。因此 $U_\lambda$ 的右特征等式在这里成立。记
$$
        R_t=\mathcal P^t-
                   \sum_{\lambda\le3}\gamma_\lambda^t U_\lambda J_\lambda .
$$
先有 $R_t\mathcal P=R_{t+1}$。在固定的 $D_0$ 上，由[全部有限矩的实谱余项](../relative/variation.md#整格势在所有有限矩的谱尾)及 (2) 有 $\|R_t H\|_{\mathcal B}\le C e^{-\epsilon' t}\|H\|_a$。仅在这一个固定有限维空间上用高矩与高次层权。于是由 (6) 得
$$
               \|R_{t+1}\|_{\mathcal B^B\to\mathcal B^B}
                      \le C e^{-\epsilon't}+
                             \tfrac12\|R_t\|_{\mathcal B^B\to\mathcal B^B}.
$$
几何求和即得 (3)。没有把对所有柱函数逐个成立的衰减直接当成算子范数衰减。

## 取商

$\partial$ 对半径 $r$ 的柱项在 $L^a$ 的费用至多 $C(1+r)^3\|F\|_a$，故按 (1) 绝对求和。也可先在给定 $B_R$ 后取条件平均再送 $R$，证明结果与分解无关。要在核上传递，取给定粗根两种补法后的[远端相等耦合 (4)](../modulus/letter.md#给定同一份粗外表的两份细表) $A',A''$。则
$$
   \partial_c\mathcal P F
       = E\left[\sum_i\big(\tau_i F(A')-\tau_i F(A'')\big)
                                          \ \middle|\ Y_{\ne0}\right].
                                                                    \tag{7}
$$
对柱函数这是[商上的作用 (5)](../modulus/letter.md#商上的作用)。支在 $B_r$ 的一项，右端全部位置间的绝对和在一阶平均至多 $C_a (1+r)^3\|F\|_a$。距根 $O(1+r)$ 内直接用边缘支配，在外部用指数耦合概率及 Hölder。按 (1) 求和并用 (5) 的连续性，得 (7)。对任意 $\partial F=0$，在一个满测集上任意有限次改写的平移势总差均为零，因每次改写的单点下界保持绝对连续，所有有限改写的候选可数。耦合两端几乎处处只差有限位，故 (7) 右端为零。

核现在是闭不变子空间。对核内的 $F$，在 (3) 中从最大的 $\gamma_\lambda$ 起依次除幂取极限，见每个 $U_\lambda J_\lambda$ 也保核。因此 (3) 在商上取同样的范数上界，给出开头结论。

这里没有断言所有局部可积的改字闭路方向都能作这种提升。式 (2) 只在已有同一势的层分解时使用。

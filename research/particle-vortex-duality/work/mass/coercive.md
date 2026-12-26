# 无移除限制的粗键与模长能量界

**研究推导，待复核。** 为[深窗中的磁荷代价](rigid.md)给出一个确定性估计。这里“无移除限制”指可以使用全部键和全部站点，容许粗化历史中有任意移除区。只要每一步的圆周键平均准确，标量平均的误差按原软钉能量计。没有给真实细场的全部能量取期望。

## 离散陈述

最粗边长 $M\ge3$，高度 $j=0,\ldots,N$ 的边长 $5^jM$，$L=5^N$。置
$$
   g_j=E 5^{-j/2},\qquad x_j=d\,5^{-j},\qquad
                  r_j=x_j/g_j,\qquad \kappa>0 .
$$
$d$ 取固定正紧区间，$E>0$。每层有复标量 $Z_j$ 和单位圆周键 $U_j$，满足 GG 的
$$
                  U_{j-1}=\mathrm{avuC}(U_j).
$$
用[原树路、平均和协变差](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperAv.lean#L45-L89)及[软钉平方](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperRegF.lean#L39-L46)。$F$ 是最细面角的任何实提升，弧度单位，甚至不要求预先闭合。设
$$
\begin{aligned}
   \mathcal E={}&
       \tfrac12\sum_l|D_{U_N}Z_N(l)|^2+
          \kappa g_N^2\sum_q(|Z_N(q)|^2-r_N^2)^2+
                   \frac1{2g_N^2}\sum_p F(p)^2\\
       &+\sum_{j=1}^N\sum_y
           |Z_{j-1}(y)-\mathrm{avz}(U_j,Z_j)(y)|^2 .
\end{aligned}                                                       \tag{1}
$$
将 $Z_0$ 换到非负实规范，令 $a_l$ 为同一规范下 $U_0(l)$ 的主角。若有零点，可在零点任取相位。则
$$
   \boxed{\qquad
      \sum_q (|Z_0(q)|-r_0)^2+E^{-2}\sum_l a_l^2
                                      \le C_{\kappa,d}\,\mathcal E .
   \qquad}                                                          \tag{2}
$$
常数与 $N,M,E$ 无关。注意 (1) 在最细层保留真实的模长势，其余各层只读软钉。这里不含质量反项，反项在[末层点态界](rigid.md#保留塔的能量)中另行处理。

## 相邻两块

固定最粗键 $l=xy$，取两端块的最细后代，沿周期缝展开为 $2L\times L\times L$ 的站点长方体 $B$。记 $B_j$ 为第 $j$ 层的同两块后代，$L_j=5^j$。取 $\mathcal E_l$ 为 (1) 在 $B$ 内的全部站、内键、内面及各 $B_{j-1}$ 上软钉项的总和，记 $s^2=E^2\mathcal E_l$。用 $\langle\cdot\rangle_B$ 表站平均，$w_j=Z_j/r_j$。由 (1)，
$$
 \begin{gathered}
     L\sum_{p\subset B}F(p)^2\le 2s^2,\qquad
     L^{-1}\sum_{a\subset B}|D_{U_N}w_N(a)|^2\le C_ds^2,\qquad
       \langle(|w_N|^2-1)^2\rangle_B\le C_{\kappa,d}s^2 .
 \end{gathered}                                                       \tag{3}
$$
确实 $r_N=d/(E\sqrt L)$，$\kappa E^2 g_N^2 r_N^4=\kappa d^4/L^3$。每步将软钉差除以 $r_{j-1}$，在 $B_{j-1}$ 的均方根误差为
$$
     \left\langle\left| w_{j-1}
          -\frac1{125}\sum_t\mathrm{trans}(U_j,\cdot,t)\,
                            w_j(5\,\cdot+t)\right|^2
                                 \right\rangle_{B_{j-1}}^{1/2}
                      \le C_d s/L_{j-1}.                           \tag{4}
$$
因为 $\mathrm{avz}$ 中的 $\sqrt5$ 由两个 $r$ 相消。每步平均是均方根收缩，误差几何可和。若 $s\ge c_0>0$，由 (3) 的势能和 (4) 即有 $|w_0(x)|+|w_0(y)|\le C(1+s)$。再用 $|a_l|\le\pi$，得到
$$
            (|w_0(x)|-1)^2+(|w_0(y)|-1)^2+a_l^2\le C s^2.          \tag{5}
$$
下文取 $s<c_0$，常数 $c_0$ 充分小。

## 小能量下的实角

因 $|F|\le\sqrt2 s$，基本三胞的六面和属于 $2\pi\mathbb Z$ 又必小于 $2\pi$，故 $F$ 在 $B$ 中闭合。可在 $B$ 取一份实键势 $A_N$，满足
$$
            d_{\rm lat} A_N=F,\qquad
                \sum_{a\subset B} A_N(a)^2
                        \le C L^2\sum_{p\subset B}F(p)^2 .
                                                                    \tag{6}
$$
例如将各轴的站点区间按两个端点作偶折返，按链拉回面到边长 $2(2L-1),2(L-1),2(L-1)$ 的环面。外差分与拉回交换，面在其面内两轴反射下变号，均值零，平方范数只增固定倍。在非零频率用 $d_{\rm lat}^*\Delta_+^{-1}$，最小正频率至少 $c/L$，得 (6)，再限制回原盒。$U_N$ 与 $\exp(iA_N)$ 之比平坦，可由一份站点规范消去。

取 $\mathcal Q_k^{(a)}$ 为边长 $a$ 的 $k$ 形式平均，在三轴的 $a^3$ 个偏移上平均相应的 $a^k$ 个元胞之和。取
$$
       A_j=\mathcal Q_1^{(L/L_j)}A_N,\qquad
             F_j=\mathcal Q_2^{(L/L_j)}F .
$$
这里只用 $B_j$ 的内键和内面，所有细元胞都在 $B$ 内。$d_{\rm lat}A_j=F_j$。由五进位分解等于逐步平均。行绝对和为 $a^k$，列绝对和至多 $a^{k-3}$，故在计数平方和上代价至多 $a^{2k-3}$。由 (3)、(6)，
$$
       \sum_{b\subset B_j}|A_j(b)|^2\le C L_j s^2,\qquad
       \sum_{p\subset B_j}|F_j(p)|^2\le 2s^2/L_j .                  \tag{7}
$$
因而每一级小圈的填面实和不跨支，每条圈至多用六十枚面，见[理想键平均](../guard/half.md#实面提升与角字符)。

现在逐层调整站相位。第 $j$ 层已经取 $U_j=\exp(iA_j)$，令 $\alpha_{y,t}$ 是从块角点到偏移 $t$ 的树路积分，$\bar\alpha_y$ 是其块平均。原平均后的粗键实代表是 $A_{j-1}-d_{\rm lat}\bar\alpha$，见[粗化的树相位](../diagonal/collar.md#从右逆得到相对角)。将粗站标量乘 $\exp(-i\bar\alpha)$，键恰改成 $\exp(i A_{j-1})$。起初细层规范在每次粗化时通过块角点传递，故 (4) 中运输相位只需换成 $\exp(i(\alpha_{y,t}-\bar\alpha_y))$。这也可从五步直路和两侧树路在 $\mathrm{loop}$ 中的符号直接看出。按 (7)，
$$
  \left\langle\frac1{125}\sum_t
               |\alpha_{y,t}-\bar\alpha_y|^2\right\rangle_{B_{j-1}}^{1/2}
                                   \le C s/L_j .                   \tag{8}
$$
每条树路长度固定，每根内键用有界次数。比较只在各层的两块内部，外面的键或标量不参与。

## 一个共同站相位

在上述实角规范中，把 $w_N$ 逐点投影到单位闭圆盘，所得为 $v_N$。这个投影是非扩张的，且与相位乘法对易。于是
$$
 \langle |w_N-v_N|^2\rangle_B\le C s^2,\qquad
      \sum_{a\subset B}|d_{\rm lat}v_N(a)|^2
       \le 2\sum_{a\subset B}
                          (|D_{U_N}w_N(a)|^2+|A_N(a)|^2)
       \le C L s^2 .
$$
普通盒 Poincaré 界给 $v_N$ 与其均值的均方根差至多 $C s$。由 (3)，$\langle (|w_N|-1)^2\rangle_B\le C s^2$，所以该均值距单位圆至多 $C s$。取圆上一点 $\zeta$ 使 $\langle |w_N-\zeta|^2\rangle_B^{1/2}\le C s$。

由 (4)、(8) 和
$|e^{iu}z-\zeta|\le |z-\zeta|+|u|$
可逐级传递
$$
   \langle|w_{j-1}-\zeta|^2\rangle_{B_{j-1}}^{1/2}
       \le \langle|w_j-\zeta|^2\rangle_{B_j}^{1/2}+ C s/L_{j-1}.
$$
故两端 $w_0$ 都在 $\zeta$ 的 $Cs$ 邻域，且 $A_0(l)$ 由 (7) 至多 $Cs$。恢复末层非负实规范后 $|a_l|\le C s$，证得 (5)。将 (5) 对最粗键求和，每个最细元胞及每层的软钉项在各份 $\mathcal E_l$ 中只出现有界次，除回 $E^2$ 即得 (2)。

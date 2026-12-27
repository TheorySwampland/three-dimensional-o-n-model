# 在一枚小胞内作原格平均，保持整份低层递推

**研究推导，待复核。** 用[真实移动参照](mobile.md)、[私人核](carrier.md)及[多位置的高矩估计](diagonal.md)。取 $u_j=2r_j$，$r_j=\epsilon_0 S_j$。可在最初取 $b$ 时预留 $M=b$ 的空间和整除要求。以下缩小 $\epsilon_0$ 后保持 $8\epsilon_0$ 小于[单胞支撑](carrier.md)的全部余量，再选 $b$。随后不因取高矩而改变通道。

## 声明

[实际低层递推 (1)](signal.md#实际上界和固定长度的极限)中的 $L_{i,l},M_{i,l}$ 及该页的极限，满足任意固定 $1\le p<\infty$ 及任意层权 $m$ 的估计
$$
 \boxed{\quad
               \|L_{i,l}\|_{p,m;q_{i+l}}+\|M_{i,l}\|
                                 \le C_{p,m}e^{-c_p l}.
       \quad}                                                        \tag{1}
$$
深度和统一性如该页，$1\le l\le C_* L$。这里仍用原来的 $M_{i,l},L_{i,l}$。下面改变真壁的表示，保持每一步读出的字母函数。

## 细分格位

写 $s_j=S_j/M$。原来的 $D_{j,*}=J_{S_j}$ 可不重复铺作 $s_j J_M+J_{s_j}$。定义
$$
 \begin{aligned}
     \mathfrak A_j^\square G&=\frac1{M^3}\sum_{e\in J_M}
                             E[\vartheta_{s_j e}G\mid Y^j],\\
     C_j^\square X&=E_\mu\left[
             \frac1{s_j^3}\sum_{v\in J_{s_j}}\vartheta_v X
                                      \ \middle|\ \partial Q_{u_j}\right].
 \end{aligned}
$$
$G$ 在 $u_j$ 壁，$X$ 在 $r_j$ 壁或其内。内端 $X$ 的原预测写作 $X^\circ=E_\mu[X\mid\partial Q_{r_j}]$。若 $X=X^\circ$，用其原样即可。以下 $m_{j,p}$ 用 $u_j$ 计，原壁阶矩写 $m_{j,p}^0$。则有
$$
 \begin{aligned}
       \mathfrak A_j^* X&=
                  \mathfrak A_j^\square C_j^\square X+\mathfrak I_j N_j X,\\
       \mathcal P_j\mathfrak A_j^\square G
                   &=\mathfrak A_{j+1}^\square \mathcal T_{j+1:j}G
                                           +\mathfrak I_{j+1} E_j G,\\
       m_{j,p}(C_j^\square X)&\le C_p m_{j,p}^0(X^\circ),\\
             \|N_j X\|_{j,p}&\le C_p m_{j,p}^0(X)
                                     \quad(X=X^\circ),\\
             \|E_j G\|_{j+1,p}&\le C_{p,b} m_{j,p}(G).
 \end{aligned}                                                       \tag{2}
$$
$N_j,E_j$ 的输出都为等变零和核。内端有界制备时 $\|N_j X\|_{j,p}\le C\|X\|_\infty$。上确界均有固定倍上盖。

首行在 $s_j e$ 处把小胞内的平均投到该点的 $u_j$ 壁，差按[移壁修正](carrier.md#两种位移集合)与 $W_{j,c}-p_c$ 相乘，只需在该壁或内盒能碰根信号时保留，最后预测到 $r_1 S_j$ 壁。这里 $p_c$ 为固定等变概率向量。其它格信号在该小壁外。第二行先求和再按
$$
                    M J_b+J_M=bJ_M+J_b=J_{bM}
$$
重排，各项都只计一次。于是外平均为 $s_{j+1}J_M$ 上的 $M^{-3}$ 倍，内和为 $s_j J_b$ 上的**未归一**和。将后者投至相应 $u_{j+1}$ 壁，所生零和修正同首行，得第二行。余下的各矩估计由塔式和条件 Jensen。具体地，$C_j^\square$ 只用 $X^\circ$，各小壁的四倍盒含在 $Q_{4u_j}$。碰根时支撑及所需小壁的四倍盒均在根的 $Q_{r_2 S_j}$ 或 $Q_{r_2 S_{j+1}}$ 内，先在该自由盒下用条件 Jensen，再以[固定比例切口](../stress/volume.md#一张切口的代价)比较各子盒。上确界不需切口。

此外有准确塔式
$$
             C_{j+1}^\square A_j X=\mathcal T_{j+1:j} C_j^\square X .
                                                                    \tag{3}
$$
左边 $A_j=b^3 T_j$ 按旧中心预测。移位后相应的 $r_{j+1}$ 壁在 $u_{j+1}$ 壁内，故可撤掉。此时小胞平均用 $J_{s_{j+1}}=s_j J_b+J_{s_j}$，$b^3$ 与 $J_b$ 上的平均相消。在各 $s_j e$ 处插入 $u_j$ 壁即得右边。

## 原制备向外

取 $j=i+l$，记
$$
      G_l=C_j^\square X_{i,l},\qquad
            F_j=C_j^\square f_j,\qquad
            m_l=M_{i,l} .
$$
$X_{i,l}$ 为[原低层递推](signal.md#实际上界和固定长度的极限)的真壁列。于是 $G_1=\mathcal T_{i+1:i} F_i$，$G_{l+1}=\mathcal T_{j+1:j}(G_l-F_j m_l)$。由该页的一阶、(2) 及制备有界，
$$
               m_{j,1}(G_l)+|m_l|\le C e^{-c l},\qquad
               \|G_l\|_\infty\le C_1^l,\quad \|F_j\|_\infty\le C.
$$
应用[高矩估计 (1)](diagonal.md#高矩估计)至连续 $k$ 步。其间各次减掉 $F_j m_l$ 后只传不超过 $k$ 次，按上确界至多 $C_k e^{-c l}$。得到
$$
          m_{j+k,p}(G_{l+k})
                  \le \tfrac12 m_{j,p}(G_l)
                                +C_{k,p} e^{-c l}
                                +C_{k,p}e^{-c_p H} C_1^l .
$$
$H/L\to\infty$，$l\le C_* L$，末项并入中项。各余类从前 $k$ 步迭代即有 $m_{j,p}(G_l)\le C_p e^{-c_p l}$。

在字母上按 (2) 写作
$$
              L_{i,l}=\mathfrak A_j^\square G_l+\mathfrak I_j V_l .
$$
$V_1= E_i F_i+B_i N_i f_i$。以后按
$$
                V_{l+1}=B_j(V_l-N_j f_j m_l)+ E_j(G_l-F_j m_l) .
$$
这保证每步的字母函数满足原递推。一阶由 (2) 及 $\|B_j\|_{1\to1}\le1/2$ 给出 $\|V_l\|_{j,1}\le C e^{-c l}$。高矩先用任意整数 $p\ge2$，按[私人项 (5)](diagonal.md#私人项)连续传 $k'$ 步，(2) 控制中途的给定项，$B$ 在不超过 $k'$ 步的任意矩有固定倍上盖，故 $\|V_l\|_{j,p}\le C_p e^{-c'_p l}$。取 $p$ 为所需矩以上的整数即可。上确界至多 $C_2^l$。

最终读到全格字母时，条件 Jensen、根概率正底和自由切口给出无层权的任意固定矩指数衰减。另有[完整环 (2)](carrier.md#两种位移集合)给的第 $n$ 空间层一阶上盖 $C C_2^l e^{-c n}$，按上确界提高至所需矩。取此界与前一无层权估计中充分小比例的插值即得 (1)。每个固定 $l$ 的极限已有柱及层尾收敛，故亦有同一上盖。

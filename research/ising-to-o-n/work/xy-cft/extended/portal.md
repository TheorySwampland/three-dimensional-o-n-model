# 只用共同报告在中间单位精确制备可读低带的点

**研究推导，待复核。** 采用[中间单位与表示空间](interval.md)的 $R,V,\lambda,m$。报告通道取[充分大的有限内部群](../analytic/anchor.md#选择有限内部群)，在完整低带上按[真格对称](dual.md#真格对称和首层的选择)预选。以下真实估计都在 $q$ 一端，支撑、平移及半径用第零层的格胞单位。$V_h$ 是本组保留的第 $h$ 层，$P_h$ 是到此空间的投影，$P_V=\sum P_h$，记 $V_+=V\ominus\mathbb R1$。$a$ 在距离中已用作盒权，以下用 $A_0=b^{\lfloor\epsilon_0\log_b R\rfloor}$，$0<\epsilon_0<1/4$ 充分小固定。

## 结论

有从 $V$ 到第零层实不变程序的线性映射 $v\mapsto U_v$，支在 $Q_{A_0/16}$，$U_1=1$，按各能量有
$$
 \begin{aligned}
            P_V\lambda_R U_v&=v,\qquad
         \|U_v\|_\infty\le (R/A_0)^h R^{o(1)}\|v\|,\\
       m_w(U_v)&\le C_\eta (R/w)^{h+\eta}\|v\|
                         \qquad(A_0\le w\le R),\quad v\in V_h .
 \end{aligned}                                                     \tag{1}
$$
$\eta>0$ 任意固定，$m,\lambda$ 均先给原角作预测。以 $R$ 为单位在任意固定正半径的壁上，$U_v$ 与物理点 $v$ 的[连续原格列](moving.md#结论)之差在 $m$ 中趋零。特别地，有限枚这类互离插入与任意互离磁腿可共同取极限。没有声称 $m_w(|U_v|)$ 也有 (1) 的衰减。

## 按能量排序的反解

在 $A_0$ 上取[字母制备 (2)](interval.md#中间单位)，作有界线性换基使 $P_V\lambda_{A_0}J=1_V$，真空列直接用常数一。写 $H=R/A_0$，$X=J c$，则 $m_{A_0}(X)\le C\|c\|$，$\|X\|_\infty\le R^{o(1)}\|c\|$。对每个 $h$，限制 $c$ 在 $V_{\le h}$，并只读 $P_{\le h}\lambda_R X$。断言此方阵有逆，上盖 $H^h R^{o(1)}$。

确实由[实际传递及逆界](terminal.md#一张固定的远壁)，
$$
   \|c\|\le H^h R^{o(1)}|\lambda_R X|,\qquad
   \sum_{k>h}|P_k\lambda_R X|\le H^{-h-\delta}O(\|c\|),
$$
其中 $\delta>0$ 小于每个相邻能层差的一半。第一式右边用**全部**至三的真实坐标。由[扣尽全带后的衰减](terminal.md#扣尽全带后的衰减)，
$$
      m_R(X)\le C|\lambda_R X|+C H^{-3-2\zeta}\|c\|.
$$
在 $R$ 壁用[不可见部分 (1)](interval.md#中间单位)并吸收，得
$$
      |\lambda_R X|\le C|P_{\le h}\lambda_R X|
                   + C(H^{-h-\delta}+H^{-3-2\zeta})\|c\| ,
$$
可缩小 $\delta$。代回即得断言。这里没有把传递矩阵当成按 $V$ 与其补空间分块对角。

从最大能量向下作归纳。对目标 $v\in V_h$ 先解上述方阵，得到 $\|c\|\le H^hR^{o(1)}\|v\|$。在 $k>h$ 的可读余量至多为 $H^{h-k}R^{o(1)}\|v\|$，按归纳用**全部方阵**的第 $k$ 层逆消去，开销仍至多为 $H^h R^{o(1)}\|v\|$。令 $U_v$ 为最后的程序，得到 (1) 第一行及 $m_{A_0}(U_v)\le H^h R^{o(1)}\|v\|$。

在 $R$ 壁再用同一吸收法得 $m_R(U_v)\le C\|v\|$，于是 $\lambda_R U_v\to v$。第 $k\le h$ 层往回传到 $w$ 只需 $(R/w)^{h+\eta}$。在 $k>h$ 的层从 $A_0$ 往前传，费用
$$
       H^h R^{o(1)}(A_0/w)^{k-o(1)}
                  \le C_\eta(R/w)^{h+\eta} .
$$
因为 $(w/A_0)^{k-h}(R/w)^\eta$ 至少是 $H$ 的一个固定正幂。高带同理，将 $k$ 换成 $3+2\zeta$。这给出 (1) 第二行。固定 $w/R>0$ 时高带为 $o(1)$，准确低坐标与原格列相同到 $o(1)$，就有声称的点逼近。多处同时取极限用[分离切盒](../transmission/finite.md#一份真场上的多盒)。

## 首磁腿

在这同一个第零层上，令
$$
            U_{m^i}=\frac{\sqrt 2\,m^i}{c_s a_{Rs}}
$$
为一枚报告标记，$i=1,2$，记号取[真壁首项 (6)](../analytic/resolve.md#在实际壁还原每一腿)。它的首项是真角 $\sqrt 2\,\sigma_0^i/a_{Rs}$，对 $1\le w\le R$ 的上盖为
$$
      m_w(U_{m^i})\le C_\eta(R/w)^{\Delta+\eta},\qquad
                   \|U_{m^i}\|_\infty\le R^{\Delta+o(1)} .
$$
固定正比例的壁上余项趋零，保留[一荷壁差 (1)](contact.md#一荷的自由壁余项)的固定正幂。取单位距的单色二点为一。这里用的是同一通道中的原始标记，$c_s$ 随历史选取，正下界只用于 $a_s c_s$。

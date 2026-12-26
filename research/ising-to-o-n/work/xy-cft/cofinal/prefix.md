# 从有场的一个剂量到真压强前缀

**原格定理，研究推导待复核。** 三维最近邻铁磁 XY 在零场自由态的磁化率端点 $\beta_\chi$。取全格自由零场普通点积的盒和 $X_s$，写 $u_s=X_s/s^3$，$H_s^{\rm mag}=1/(s^3\sqrt{u_s})$。以 $M(h)$ 记齐次正场的全格磁化，$\mathcal T_R$ 为标准固定端柱的相对角曲率，$\Pi_n=n^3[p_n(0)-p(0)]$ 为周期立方压强余项。以下只用[全部半径的单根命中 (1)](../twoleg/complete.md#结论)，不假设一荷、二荷的全列指数或场的全格距收敛。

给定 $B\ge1$，用一组二进指标 $\mathcal G\subseteq\{1,2,\ldots\}$ 满足
$$
          M(H_s^{\rm mag})\le B\sqrt{u_s},
                       \qquad s=2^i,\quad i\in\mathcal G .
$$
记 $d(j)=j-\max\big(\{0\}\cup(\mathcal G\cap[1,j])\big)$。则
$$
 \boxed{\qquad
      \sum_{j=2}^N\big(\mathcal T_{2^j}+\Pi_{2^j}\big)
                \ \le\ C_B\left(1+\sum_{j=0}^{N}2^{d(j)}\right).
        \qquad}                                                      \tag{1}
$$
若 $\sup_j d(j)<\infty$，还得到 $\sup_R\mathcal T_R+\sup_n\Pi_n<\infty$，周期边长取 $n\ge4$。下面把化学势的测试频率固定在 $\mathcal G$ 上，段与段的相对倍率不作限制。估计空档时只损线性倍率，使用的是[原整数流的二次下界](../../continuity/cumulant.md#四阶张量)。

## 不必反解磁化

记 $\mathcal A(t)$ 为[空盒的一枚弱根](../operator/absorb.md#一次尺度的结论)所需的命中比较常数，固定其完整倍率，故 $\sup_t\mathcal A(t)<\infty$。给定 $s=2^i$ 满足上述磁化条件，直接用 $h=H_s^{\rm mag}$、$m=M(h)$。向内取 $t=2^{-b}s$，$b$ 充分大且只依赖 $B$ 和已有常数。忽略 $i<b$ 的有限多个指标。由[滑动红外](../../infrared/scale.md)有
$$
 \frac{u_s}{u_t}\lesssim\frac ts,\qquad
 \frac{X_s}{X_t}\lesssim (s/t)^2 .
$$
从而
$$
   \mathcal A(t)m^2/u_t\lesssim B^2 2^{-b},\qquad
      t^3hm\le B 2^{-3b},\qquad
   \frac{\mathcal A(t)m}{h X_t}\lesssim B 2^{2b}.
$$
故可在 $t$ 使用[吸收路带权计数 (2)](../operator/absorb.md#带权计数)，取得 $c_B>0$ 使横向核有
$$
       h\sum_y K_h(0,y)e^{c_B|y|_\infty/s}\le C m .
$$
由[化学势的体压强 (3)](../../lee/screen.md#转为体压强)，取 $\mu=c_B/s$，有
$$
               g_{\beta_\chi}(\mu)\le C hm\le C B/s^3.               \tag{2}
$$
这里 $\mu$ 对应时间边上的纯虚偏移。只用一个物理场强的上界，施加的磁化率单位就是盒和，不需要轴值与盒单位的下比较。

## 把短柱费用的系数压小

取 $j\ge i$，$R=2^j$，标准柱长 $n=2R+2$，取 $l=n/2$。令 $Z_n$ 表其端角配分，$v=(n-l)\mu$，$T_j=\mathcal T_{2^j}$。按[长短柱及固定端的谱比较](../operator/cylinder.md#虚角的长柱和短柱)，
$$
   \frac{v^2}2 T_j
         \ \le\ \log\frac{Z_n(-\mathrm i v)}{Z_n(0)}
         \ \le\ C T_{j-3}+C R^3 g_{\beta_\chi}(\mu).
$$
右式中 $R$ 取充分大的二次幂，故短柱的端面分片只用 $R/8$ 的标准柱。左式把一端的全部源边作同一偏移，使用[允许固定外标签的整数电流 (3)](../../continuity/cumulant.md#四阶张量)。零处整数流的方差就是 $\mathcal T_R$。这一步对全部实 $v$ 有效。因此
$$
          T_j\le C_B 4^{-(j-i)}T_{j-3}+C_B 2^{j-i}.                 \tag{3}
$$
先选 $k_0\ge3$ 使 $C_B4^{-k_0}\le1/2$，对 $j\ge k_0$ 取 $i=j-k_0-d(j-k_0)$。若 $i\ge b$，由 (3) 得
$$
                  T_j\le\tfrac12 T_{j-3}+C'_B 2^{d(j-k_0)}.         \tag{4}
$$
若 $i<b$，由裸界 $T_j\lesssim2^j\le 2^{b+k_0}2^{d(j-k_0)}$，同样成立。固定多个小指标扩大常数。

对 (4) 从 $k_0$ 到 $N$ 求和吸收短柱项，再用[单柱给压强](trace.md#只要求一只柱) $\Pi_{2^j}\lesssim T_{j-5}$ 即得 (1)。若 $d$ 一致有界，在 (4) 中先取有限前缀最大值就得 $\sup T_j<\infty$。对一般整数 $R$，由[串联和端片](../../large-charge/partition.md#刚度沿尺度的下界)在 $R/64$ 与 $R/32$ 之间取二进半径即可。$\Pi_n$ 用[一次加倍](trace.md)及逐轴压强单调性补齐。

## 阈值和空档的区别

若 $\mathcal G$ 只给正下密度，则 (1) 本身不能推出线性前缀。每段连续空档长 $l$，其右侧所需的和为 $O(2^l)$。输入若在所有尺度成立，则没有这个损失，应用见[全压强](bound.md)。

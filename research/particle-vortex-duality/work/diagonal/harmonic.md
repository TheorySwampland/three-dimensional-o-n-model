# 从跨周期的对称差到最低非零频率

**研究推导，待复核。** 沿用[一单位恒曲率联络](seam.md)，取其中 $\mathcal E_L$ 上的终点键平移 $V$、压平的闭键表 $u$ 及 $\beta=2\pi/L^2$。记
$$
             p=2\pi/L,\qquad
      f_1(x)=\cos(p x_i),\qquad f_2(x)=\sin(p x_i),
$$
在键上用起点取值。对实对称角二次型 $H$，令
$$
         \mathcal B(H)=p^{-2}\Big(\sum_{\alpha=1,2}
                 H(f_\alpha u,f_\alpha u)-H(u,u)\Big).
$$
以下 $\mathbb E^{(0)}$ 是[指定质量的零周期律](zero.md)，包括全部辅助数据。用 $\Delta_\pm Q=Q(UV^{\pm1})-Q(U)$。记 $G=\Psi_{\rm eff}$，尚未计入角切口。

## 结论

在每个固定 $N>h$，沿充分大容许环面，
$$
 \begin{aligned}
  \mathbb E^{(0)}\mathbf1_{\mathcal E_L}
         (\Delta_+G+\Delta_-G)
    &=\beta^2\mathbb E^{(0)}\mathbf1_{\mathcal E_L}
                                      \mathcal B(G'')+o_{N,h}(L^{-1}),\\
  \limsup_{L\to\infty}\frac{g^2}{L^3}
        \mathbb E^{(0)}\mathbf1_{\mathcal E_L}\mathcal B(G'')
    &\le 1+C/B+o_h(1).
 \end{aligned}                                                       \tag{1}
$$
第二行右侧对 $N>h$ 一致，$C$ 不依赖 $B$，小量按先取 $B$ 再取 $K',h$ 的顺序。第一行的误差**不需要**对 $N$ 一致。这里 $u$ 是有周期的闭键表，通常不是单值实站表的梯度。因此不直接对 $G''(u,u)$ 使用全局 Ward 恒等式。

## 逐中心的 Taylor 系数

按[积分相位后的分解](orbital.md#逐项-ward-公式与局部性)，$G=c_{\rm ext}+\sum_o A_o$。给定中心 $o$，用[局部小势 (5)](seam.md#每个中心的局部小势)和该中心自己的规范不变性，把 $A_o(UV^{\pm1})$ 换成 $A_o(Ue^{\pm\mathrm i\beta v^o})$。两套输入在半径 $R_L$ 的球内完全相同，故[跨背景尾 (3)](orbital.md#逐项-ward-公式与局部性)给这个替换在 $\mathcal E_L$ 上的绝对期望误差为 $O_{N,h,m}(L^{-m})$，对任意 $m$。这是 $R_L/n_0\gtrsim(1+\log L)^4$ 的用途。正负小势直接在单一背景上作二阶 Taylor，得到
$$
       \Delta_+ A_o+\Delta_- A_o
               =\beta^2 A_o''(v^o,v^o)+\text{余项}
$$
在上述替换后成立。每个指定三阶偏导一致有 $C_N$ 界，$\|v^o\|_1$ 至多为 $C_h(1+\log L)^C$，所以对 $L^3$ 个中心求和的 Taylor 余项至多为
$C_{N,h} L^3\beta^3(1+\log L)^C=o_{N,h}(L^{-1})$。

在中心 $o$ 记 $q_b$ 为键起点第 $i$ 坐标减中心坐标的最短有向代表，半周期二选一固定。此记号仅在本节使用。由[逐项 Hessian 尾 (4)](orbital.md#逐项-ward-公式与局部性)，$\mathcal E_L$ 上算期望时，可将上述二次型的 $v^o$ 换成全表 $qu$，误差比 $L$ 的任意负幂小。又能将
$$
                         A_o''(u,q^2 u)
$$
以同等误差换成零。确实在球内取 $X$ 这份实站表的提升，减去中心处的值。把碰球的所有扩大孔团完整包括，各团内该表常值，外部未读团取零，其余外站可取零。所得单值周期站表 $\lambda$ 的梯度支在 $\mathcal I$、在球内等于 $u$，上确界至多 $C_h L$。故上述第一槽可换成 $D\lambda$ 再用[逐项 Ward 公式 (2)](orbital.md#逐项-ward-公式与局部性)。只在做这个替换时使用了定层的 Hessian 空间尾。

由对称性，
$$
 A_o''(qu,qu)-A_o''(u,q^2u)
       =-\tfrac12\sum_{b,b'}(q_b-q_{b'})^2 u_b u_{b'}
                                       \partial_b\partial_{b'}A_o .
$$
两键都在球内时将平方换成
$2[1-\cos(p(q_b-q_{b'}))]/p^2$
只付 $C p^2 R_L^4$ 的系数误差。两键的局部个数、$u$ 的上界及该中心的导数只再付对数幂和定层常数，故单中心误差为 $o_{N,h}(1)$。球外按同一指数尾即可。换后恰为 $\mathcal B(A_o'')$。求和证明 (1) 第一行。这里必须先按中心做局部抵消，然后才把不同中心的 Hessian 相加。

## 固定相位项与团角协方差

按照[相位积分公式 (11)](../convex/phase.md#共同相位积分后的-ward-等式)，
$$
    G''=g^{-2}H^{\rm f}+
             \mathbb E_{\nu_U}\mathcal K_\alpha-C_U,\qquad
       (C_U)_{bb'}=\operatorname{Cov}_{\nu_U}
                             (\partial_b\Psi,\partial_{b'}\Psi).
$$
$\nu_U$ 为固定其余数据后真正的相位条件概率。$K=0$ 由终点面读出，故不改变此公式。因 $f_1^2+f_2^2=1$，每份 $\mathcal B(\mathcal K_\alpha)$ 都是[固定相位二次差 (6)](../convex/phase.md#在角方向保留二次系数)的两项和除以 $p^2$，这条差界不要求 $u$ 为梯度。$\|Df_i\|_\infty\le p$，故
$$
      |\mathcal B(\mathcal K_\alpha)|
          \le C\mu^{-2}\mathbb E_{\pi_\alpha}\!
             \sum_x\big(|u_x|^2+\mu^{-2}|\nabla u_x|^2\big)
                                           (1+[|Z|^2]_x),
                      \qquad \mu=\sqrt B\,g .
$$
取相位和整个外部平均。事件 $\mathcal E_L$ 在此条件中已固定，求上界时可舍去指示。用[压平矩 (2)](seam.md#非周期站表的压平)和[零周期的实际四阶矩](zero.md#结论)，和的期望除以 $L^3$ 的上极限有统一常数界。故 (1) 第二行中这一部分至多 $C/B$。

再由[相位混合](../current/mixing.md#几何和假设)，同[固定质量的角二次型估计](../current/patch.md#角二次型中的抵消)取权 $u_b u_{b'}$，有
$$
            \mathbb E^{(0)}|u_b u_{b'}(C_U)_{bb'}|
                     \le C_m g^m e^{-c d_\square(b,b')}
$$
对任意固定 $m$ 成立。这里 (2) 的 $O_{h,p,m}(L^{-m})$ 在取充分大环面后可吸收。作用 $\mathcal B$ 时，系数至多为两键格步距离平方，故按盒求和只付 $n_0=5^h$ 的固定幂。此项在 (1) 第二行中比 $g$ 的任何固定幂小。

## 纯角主项

因 $Du=0$，[纯角局部面界](../convex/response.md#纯角项的局部面界)给 $H^{\rm f}(u,u)=0$。写 $w_\alpha=f_\alpha u$。在 $\mathcal E_L$ 上有 $Dw_\alpha=Df_\alpha\wedge u$，此处指离散乘积规则，分量为
$$
       (D_r f_\alpha)(x)u_{x+e_r,s}
                         -(D_s f_\alpha)(x)u_{x+e_s,r} .
$$
因 $D_r f_\alpha$ 只在 $r=i$ 非零，且 $\sum_\alpha|D_i f_\alpha|^2=4\sin^2(p/2)$，对比 $u=e_j$ 的未压平值，(2) 使
$$
 \begin{aligned}
   \limsup_L\frac{\mathbb E^{(0)}\mathbf1_{\mathcal E_L}
                      \sum_\alpha\|Dw_\alpha\|^2}{L^3p^2}
                          &\le 1+C_m g^m ,\\
   \limsup_L\frac{\mathbb E^{(0)}\mathbf1_{\mathcal E_L}
                      \sum_\alpha\|\nabla Dw_\alpha\|^2}{L^3p^2}
                          &\le C_m g^m .
 \end{aligned}
$$
第二行用二阶差分 $O(p^2)$ 和 $\nabla u$ 的小量。$\mathcal Q$ 包含读到 $\mathcal I$ 的折叠中心，故可用[折叠比较 (2)](../convex/response.md#结论)。再用[纯 Maxwell 的频率上界 (8)](../current/heavy.md#纯角能量的长波归一)，每个 $H_s(w_\alpha,w_\alpha)$ 至多为 $\|Dw_\alpha\|^2+C\|\nabla Dw_\alpha\|^2$。这给主项上界 $1+o_h(1)$，合并即得 (1)。

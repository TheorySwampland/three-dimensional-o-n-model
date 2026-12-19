# 横向核的首击与补偿

本页把[相对角压强](angle.md)的右侧写成正场首击的测度平均。与[双副本开迹](prefix.md)相比，这里的尾段有直接上界。尚需消除末节的自由面损失。

## 首击公式

采用[横向逐步削弱](../transverse.md)的记号，以下用 $K_p$ 表示横向核以免和传输量 $T$ 混淆。有限图的外场为 $h=u+v$，其中 $u,v\ge0$。给定 $p\in[0,1]^V$，耦合为 $p_ip_jJ_{ij}$，场为 $p_i h_i$。令 $m_p(h)$ 是该模型的纵向均值。记 $p'=p^{i,s}$ 只将 $p_i$ 乘 $\sqrt s$，$R_h=Z_{p'}(h)/Z_p(h)$。任意 $w\ge0$ 的响应函数
$$
U_w(p,i)=\sum_y K_p(i,y)p_y w_y
$$
满足
$$
U_w(p,i)=\frac12 p_i w_i\int_0^1R_h\,ds+
\sum_j\frac{p_i p_j J_{ij}}2\int_0^1R_h U_w(p',j)\,ds.\tag{1}
$$
这里 $w$ 只在读取时使用，传播核的场始终固定为 $h$。公式是横向逐步削弱中 (4) 乘 $p_yw_y$ 后求和。允许任意有限非负 $h$，因为只用 $0<R_h\le1$ 和收敛，无需其统一下界。

令截面 $F$ 分离 $u,v$，两者的支撑与 $F$ 不交。以 $u_i$ 为起始质量、初始 $p=\mathbf1$，沿 (1) 右边的正传播核在首次到达 $F$ 时停下，得到落在 $(p,x)$ 上的有限正测度 $\mu$。有限性和任意有界尾段的收敛由[余项估计](../transverse.md)给出，即 $n$ 步余项至多 $\text{常数}\,(d_*|V|)^n/n!$。不要求传播核为概率。令 $A$ 是删掉 $F$ 后包含 $u$ 支撑的所有分量之并。首击时 $p_i=1$ 对 $i\notin A$ 成立。对任意支撑于 $V\setminus A$ 的 $w\ge0$，
$$
u^\mathsf T K_{\mathbf1}w=\int U_w(p,x)\,d\mu(p,x).
\tag{2}
$$
这因停止前的局部项为零，未达截面的路径对右端无贡献。

## 上界与检测

记 $m=m_{\mathbf1}(h)$。由非负性和 Ward 恒等式，
$$
U_v(p,x)\le U_h(p,x)=m_p(h)_x\le m_x.
$$
最后一步来自耦合及非负场的 Ginibre 单调性。还可利用横向核随场下降，给出 $U_v(p,x)\le m_p(v)_x\le m_{\mathbf1}(v)_x$。因此
$$
T=u^\mathsf T K_{\mathbf1}v\le\int m_{\mathbf1}(v)_x\,d\mu(p,x).\tag{3}
$$
若 $C_p$ 为相同耦合下的零场单分量核，由总点积的场单调性和平行响应不超过横向响应，
$$
2C_p(x,y)\le \langle s_x\cdot s_y\rangle_{p,h}
\le 2K_p(x,y)+m_p(h)_x m_p(h)_y.\tag{4}
$$
取 $S\subset F$，$y\notin A$。写 $C^B$ 为诱导子图 $B=V\setminus A$ 的自由零场单分量核。于是
$$
m_y\ge(K_{\mathbf1}u)_y
\ge\int_{x\in S}\big(C^B(x,y)-m_xm_y/2\big)_+\,d\mu(p,x).
$$
如果 $F$ 有 $k$ 个贴片覆盖，$m\le M$ 在 $F$ 上成立，并且每片 $S$ 可选 $y\in S$ 使 $\min_{x\in S} C^B(x,y)\ge q>M^2/2$，则
$$
P(u+v)-P(u)-P(v)\le2\log(2)\,\frac{k M^2}{q-M^2/2}.
$$

## 未闭合处

自由面关联 $C^B(x,y)$ 可能远小于完整图的 $C_{\mathbf1}(x,y)$。一个较弱的充分条件是，对每个贴片 $S$ 选取一组权 $w^S\ge0$ 支撑于 $V\setminus A$，该支撑上 $m\le M$ 且 $\sum_y w_y^S=1$。若在同一首击测度上
$$
\int_{x\in S}U_v(p,x)\,d\mu
\le C\frac Mq \int_{x\in S}U_{w^S}(p,x)\,d\mu,
$$
则由 (2) 直接得到 $T\le C k M^2/q$。这允许 $U_v$ 和 $U_{w^S}$ 一起受前缀削弱，毋须对每条历史恢复完整图的裸两点值。未证明此比值在临界贴片尺度上可由完整图 $q$ 控制。

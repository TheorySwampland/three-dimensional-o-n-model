# 独立的两张周期截面只检验一次负矩

**研究推导，待复核。** 本页把[有限镜像盒的充分条件](off.md)归约为一个正转移核的标量检验。取两份独立的周期图各一张真截面，算两张截面对应的半段转移向量的夹角余弦，只用其任一小的负矩。热迹随即受控，不需要另加数值假设。尚未证明这个负矩界。

## 判据

取三维最近邻铁磁球面模型，$N=3,4$ 在[周期磁化率端点](../../continuity/endpoint.md#定理) $\beta_*$，也可用[立方体开关](cube.md#结论)的 XY 选择，只要所用热力学极限为下文偶周期图的共同极限。令 $b,c$ 为两个横向周期，$T$ 为[条带转移](thermal.md#一段转移的-schur-估计)除以其最大本征值，记 $Z_h=\operatorname{Tr}T^h$。取偶整数 $4\le h\le\min(b,c)$，先用偶数 $b,c$。定义
$$
     d\pi_h(u)=\frac{T^h(u,u)}{Z_h}\,du,\qquad
             K_h(u,v)=\frac{T^h(u,v)}
                            {\sqrt{T^h(u,u)T^h(v,v)}} .
$$
$du$ 是整张截面的球面乘积概率。$\pi_h$ 是 $h\times b\times c$ 周期图上一张截面的真实边缘。$K_h$ 是以 $T^{h/2}(u,\cdot)$ 与 $T^{h/2}(v,\cdot)$ 为向量的夹角余弦，处处在 $(0,1]$。若有固定 $\alpha>0$ 满足
$$
              \boxed{\qquad
           \log \mathbb E_{\pi_h\otimes\pi_h} K_h(U,V)^{-\alpha}
                                      \lesssim bc/h^2 ,
                      \qquad}                                      \tag{1}
$$
则[二阶以上的密度矩](off.md#充分条件)成立，对指数充分接近一的每列二荷纪录有相应的磁四阶亏损正下界。两张截面独立抽取，不作全固定边界的上确界。这里的充分条件和下节的转移比较均可用于任意有限 $N$，最后从两盒返回磁四阶的结论依赖三、四分量的振幅格条件。

令 $\mu_{2h}$ 为长 $2h$ 的周期图上相距 $h$ 的两张截面联合律。设 $H(h)=\log Z_h$。直接积分给出
$$
             \mathbb E_{\pi_h\otimes\pi_h}K_h^2
                           =Z_{2h}/Z_h^2\le e^{-H(h)} .
$$
因此 (1) 由 Jensen 蕴含[热迹条件](thermal.md#稀疏网格和一座立方体)；时间比短边大时利用单调性缩短即可。反过来在热迹条件下，(1) 等价于
$$
             \log\int
             \left(\frac{d(\pi_h\otimes\pi_h)}{d\mu_{2h}}\right)^{1+\alpha/2}
                                      d\mu_{2h}\lesssim bc/h^2 ,
$$
因为 $d\mu_{2h}/d(\pi_h\otimes\pi_h)=K_h^2 Z_h^2/Z_{2h}$。这里所需方向是独立截面相对于同一个长环面的两张截面。

## 一条长记录的参考

令 $r=mh$，$m\ge1$ 整数。仍用两端各带一半层内势的路径测度 $dw$，此处用首值已归一的 $T$。记录首末两张截面为 $u,v$。令
$$
         dQ=\sqrt{T^h(u,u)T^h(v,v)}\,dw,\qquad
         dP_{2r}=\frac{T^r(u,v)}{Z_{2r}}\,dw .
$$
$Q$ 不要求归一。$P_{2r}$ 为真实的 $2r$ 周期图在此段的边缘。取 $\epsilon=\alpha/2$，则 (1) 蕴含
$$
      \boxed{\qquad
            \log\int\left(\frac{dQ}{dP_{2r}}\right)^{2+\epsilon}
                              dP_{2r}
                 \lesssim_\alpha (1+m)bc/h^2 .
             \qquad}                                               \tag{2}
$$

设
$$
           B_m(u,v)=\frac{T^r(u,v)}
                                  {\sqrt{T^h(u,u)T^h(v,v)}} .
$$
对上式左边的积分先对 $dw$ 的记录内部求和，留下的首末密度为 $T^r(u,v)$。因此该积分恰为
$$
            Z_{2r}^{1+\epsilon} Z_h^2
                   \mathbb E_{\pi_h\otimes\pi_h} B_m(U,V)^{-\epsilon}.
$$
按转移核的乘法令 $X_0=u,\ X_m=v$，中间各点独立服从 $\pi_h$，则
$$
             B_m(u,v)=Z_h^{m-1}
                     \mathbb E\prod_{j=1}^m K_h(X_{j-1},X_j).
$$
对负幂用 Jensen，并把两端也按相同边缘独立积分。因 $Z_h\ge1$，有
$$
     \mathbb E B_m^{-\epsilon}
               \le\mathbb E\prod_{j=1}^m K_h(X_{j-1},X_j)^{-\epsilon}
               \le\left(\mathbb E K_h(U,V)^{-\alpha}\right)^{m/2}.
$$
最后一步对奇、偶两组边作一次 Cauchy，每组内部各边所用截面互不相交。只用一个固定负矩，不必把负幂随 $m$ 减小。相应的 $Z$ 因子已由热迹控制，得到 (2)。

## 分离的两座实心格盒

按[两座格盒的布置](pair.md#两个横向坐标)沿 $x$ 分离，横向投影联合宽度至多 $s$，空隙至少 $d$。用 $d$ 表实际最短间距，若有界仍用有限盒 Gibbs 条件。取正偶数 $h\asymp d$，$4\le h\le d/2$。把两段 $x$ 记录都取成同一长度 $r=mh\asymp s+d$，从两座盒之间的空隙往外补足，$m\lesssim1+s/d$。横向棋盘用 $4r$ 为基长，在边长 $L=4r\,2^k$ 的大立方环面上重复 $M=(L/(4r))^2$ 份。取 $k$ 充分大使两段间隙均至少为 $h$。

沿 $x$ 点态割开两段。对任意间隙 $a\ge h$，有
$$
       T^a(u,v)=\langle T^{h/2}(u,\cdot),
                         T^{a-h} T^{h/2}(v,\cdot)\rangle
                       \le\sqrt{T^h(u,u)T^h(v,v)}.
$$
因此两段的联合律至多是上述两份独立 $Q$ 的乘积。由 (2)，$Q$ 对各自短环面在段上的边缘有 $2+\epsilon$ 阶矩，对数费用至多 $C_\alpha m(L/d)^2$。在每个 $2r\times L\times L$ 的短环面内，按[横向二阶估计](pair.md#两个横向坐标)用 $y$ 条带的二阶切分与 $z$ 条带的点态切分。明确地，$y$ 条带长 $r$、空隙 $3r$、切分参数 $r$，$z$ 同长且同空隙，故这里热迹时间与最短截面边长之比有界，二阶矩对数费用至多 $C M$。

将两次估计合并，缩小记录到各侧棋盘的 $M$ 份格盒，再按对应反射编号。各侧 $Q$ 对相应的 $\pi^{\otimes M}$ 有 $p$ 阶密度矩，对数至多 $C_\alpha m(L/d)^2$，其中
$$
                    p'=\frac{2(2+\epsilon)}{1+\epsilon}<4,
            \qquad p=\frac{p'}{p'-1}.
$$
确实先用 (2) 的 Hölder 将测试提到 $(2+\epsilon)/(1+\epsilon)$ 次，再用横向二阶矩把次数加倍。

在两座格盒各自的参考上取非负连续测试 $F(X,Y)$，各行各列的 $w=p'/2$ 阶范数都至多一。则作为积分核，它将 $L^1$ 收缩到 $L^w$，也将 $L^{w/(w-1)}$ 收缩到 $L^\infty$。取等权插值得 $L^p$ 到 $L^{p'}$ 也是收缩。对 $M$ 份乘积核仍然成立，按[棋盘测试](pair.md#对测试平方作张量积)遂有
$$
                 (\mathbb E_{P_L} F)^M
                                \le \exp(C_\alpha m(L/d)^2).
$$
取 $M$ 次根，再令大周期趋于无穷，得单对测试上界 $\exp(C_\alpha(1+s/d)^3)$。

最后按[一边加厚时的改换参考](patch.md#一边可以加厚)将所极小化的量改用次数 $w/(w-1)=2+\epsilon$，同样得到对某两份乘积参考的 $2+\epsilon$ 阶密度矩，对数上界 $C_\alpha(1+s/d)^3$。这里两侧各允许实心格盒。用于镜像对时即为[有限格盒条件](off.md#充分条件)，完成归约。

# 严格零场三处共线的退序检验

研究推导，待复核。三维最近邻铁磁球面，任一固定有限 $N\ge2$。这里全用内部正交不变的局部读数，可以取严格零场偶周期的局部极限 $\pi_\beta$。写
$$
   U=\tfrac12\sum_{|v|=1}s_0\cdot s_v,\qquad
   g(j)=\pi_\beta(s_0\cdot s_{j\mathbf e_1}).
$$
取任意固定 $\delta>0$，整数 $r\to\infty$，$L\ge r^{2+\delta}$ 也取整数。令 $x=r\mathbf e_1,\ y=L\mathbf e_1$。定义
$$
   A_{r,L}(\beta)=8\pi r^3
      \frac{\operatorname{Cov}_{\pi_\beta}(U,s_x\cdot s_y)}
                                 {g(r)-g(L)} .
$$
先取热力学极限，后取距离极限。若要用单一的远端，可始终取 $L=r^3$。

## 结论

在任一有序紧区间上一致有某个 $\sigma>0$ 使
$$
           \boxed{\qquad
              A_{r,L}(\beta)=\partial_\beta\log\rho+O(r^{-\sigma}).
                    \qquad}                                       \tag{1}
$$
分母在充分大 $r$ 严格正。若有序分支有有限右端 $b$，从分支内任一 $a$ 起必有
$$
      \lim_{c\uparrow b}\lim_{r\to\infty}
              \int_a^c A_{r,r^3}(\beta)\,d\beta=-\infty .            \tag{2}
$$
因此只须在可能的右端附近，对上述**一个短键与一个长键**的真实零场协方差给出归一后负部可积的控制。无须预知 $m$ 或 $\rho$，也无须把温度变化实际加到长键上。这里没有证明所需的下界。

## 直线上先走一段空层

由[平移不变态分类](../../input/README.md)和读数的内部不变性，可在沿 $T$ 选向的纯态 $\nu_T$ 计算。只用于严格零场的平移不变取样，不对一般边界作此替换。保持整个协方差中两项的期望不变再作中心化。记 $[U]=U-\nu_T U$，$m=m_*(\beta)$。有
$$
 \operatorname{Cov}_{\pi_\beta}(U,s_x\cdot s_y)
       =m\operatorname{Cov}_{\nu_T}(U,T_x)
                  +\nu_T\big([U]s_x\cdot(s_y-me_T)\big).
$$
末项逐内轴用[格轴正转移](interior.md#用正转移去掉平均)。先从 $U$ 的最右层到 $x$ 转移 $r-1$ 步，从 $y$ 到 $x$ 反向转移 $L-r$ 步，在 $x$ 层插入模至多一的乘子。左侧向量的范数平方是 $U$ 与过 $x$ 层镜像的协方差，右侧是单点中心化自旋与其镜像的协方差。等价地可在 $x$ 层条件独立后直接用 Cauchy。由[两能量六次幂上界](specific.md#结论)、[纵向尾 (1)](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/tail.md)及横向核上界，所留项至多
$$
                       C_\epsilon r^{-3+\epsilon}(L-r)^{-1/2}.
$$
故取 $\epsilon<\delta/2$，用[单键与纵向自旋 (2)](cusp.md#结论)，得到
$$
  \operatorname{Cov}_{\pi_\beta}(U,s_x\cdot s_y)
             =\frac{(N-1)m^2}{32\pi^2\rho^2 r^4}\partial_\beta\rho
                                          +O(r^{-4-\sigma}).
$$

另一方面
$$
            g(r)=m^2+\frac{(N-1)m^2}{4\pi\rho r}
                                         +O(r^{-1-\sigma}).
$$
纵向误差用同一尾界。横向部分由[全基本盒的谱 (1)](../thermal/inverse.md#结论)撤场得到，差谱在原点至多 $C|k|^{-3/2}$，其余频率有界。具体用 $C/|k|^2$ 支配传极限，在距原点 $r$ 处取宽 $r^{9/10}$ 的[高阶平均](../thermal/endpoint.md#频率与空间)，差谱积分至多 $C r^{-27/20}$，去平均误差按反射差分可取任意负幂。主项由 $m^2/(\rho |k|^2)$ 的连续逆变换给出，原点外截断不影响所需精度。对 $L$ 同理，取比证明 (1)。(2) 用刚度在退序端点消失。

若希望只检验一枚正向格边，可对 $v=1,2,3$ 分别取 $E_v(0)$。对应首项为 $d_{v1}/\rho$，和式仍给 $\partial_\beta\log\rho$，由[单键公式 (1)](cusp.md#结论)和同一镜面估计直接得到。

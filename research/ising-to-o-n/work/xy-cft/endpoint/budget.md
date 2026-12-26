# 收缩到三荷的两枚近负腿在全正边界下的代价

**条件推导，待复核。** 采用[端路局限](confine.md)的全部假设。在 $x$ 端取 $L_x=3x-a-b$，两处近腿及中心互距均为 $r=\lfloor\epsilon R\rfloor$ 的固定正倍。定义
$$
           H_r=C(2x-a-b),\qquad
           B_R=c_R/b_R,\qquad
           N_x=B_R H_r.
$$
有 $H_r\asymp b_r g_r$。外界取任意固定 $L/R\in[c,C]$ 的 $Q_L(x)$，先令 $\epsilon$ 充分小。记 $C^L$ 为全正边界矩。则
$$
        \boxed{\qquad \limsup_R C^L(L_x)/N_x\lesssim_{c,C}1 .
                   \qquad}                                        \tag{1}
$$
常数不随小的 $\epsilon$ 变。这里的 $B_R$ 有真实三荷的完整因子；将三个标签只按各自所在的 $\epsilon R$ 小盒条件化会多付 $\epsilon^{-(d_2-h)}$。

## 冻结一枚近腿

同[一枚近腿 (1)](raised.md#近负腿保留时的任意角边界估计)，在 $\partial Q_L(x)$ 加任意有限正场，记 $C_f$ 为其矩，$M(i)=C_f(i)$。取 $p=x+s e_1$，$s=\lfloor\delta L\rfloor$，$\delta$ 小且固定，$\epsilon$ 再取到远小于 $\delta$。同一有限自由盒先作比较再送自由极限。以下量在 $\epsilon,\delta$ 的选取次序下使用。置
$$
    V=C_f(3x-a-b),\quad X=C_f(2x-a),\quad
    K=C_f(2x-a-p),\quad P=C_f(2x-a-b).
$$
由[一访三角](shell.md#经另一端的一访)及撤场，$K\gtrsim b_r g_s$。由[一枚近腿 (1)](raised.md#近负腿保留时的任意角边界估计)第一行，$X\lesssim b_r\sqrt{g_L}$。由相同证明的[正场配对 (2)](raised.md#边界正场)，
$$
          P\le H_r+M(b) C_f(2x-a)+M(a)C_f(2x-b)
                  \lesssim b_r g_r .
$$
以上常数与充分小的 $\delta$ 无关。

对 $V,K$ 的两张表作[差向交换](../../large-charge/dipole.md#输入和交换)。在两份中消去共同的 $2x-a$，只剩 $x,p$ 两枚正差腿和 $b,*$ 两枚负差腿，$*$ 是公共场端。由此
$$
       VK\le P\,C_f(3x-a-p)+ X\, C_f(3x-a-b-p).                     \tag{2}
$$
将第二项的中性矩按负明腿接场分解，
$$
 C_f(3x-a-b-p)\le C(3x-a-b-p)+ M(p) V
                    + M(b) C_f(3x-a-p)+M(a) C_f(3x-b-p).            \tag{3}
$$
因 $M(i)\lesssim\sqrt{g_L}$ 于这里各点，$X M(p)/K\lesssim g_L/g_s$。故可先固定 $\delta$ 足够小并对大 $R$ 吸收 (3) 的 $V$ 项。

## 一枚近腿和一枚分离腿

条件于以 $x,p$ 为心的两座半径 $s/8$ 的小盒以外，在 $x$ 端用[三荷降一腿](raised.md)第二行，在 $p$ 端用一荷上界，有
$$
         C_f(3x-a-p)+C_f(3x-b-p)
                         \lesssim_{\delta,c,C}
                           \gamma_R b_r b_R\sqrt{g_R}.              \tag{4}
$$
确切地说对各固定 $\epsilon$ 在充分大 $R$ 上成立。三荷降一腿中的普通远端系数除以 $\gamma_R b_r$ 趋于零，因为固定 $\epsilon$ 下所用的三枚普通负腿互离，适用不可见假设。$\gamma$ 在 $s$ 的固定小倍处用历史上界。被吸收以后的常数因此与 $\epsilon$ 无关。同样，(3) 中的 $C(3x-a-b-p)$ 在 $c_R g_R^{3/2}$ 单位下趋零。

把 (4) 代入 (2)–(3) 并送正场至全正边界。除以 $K$ 以后，第一项至多为
$$
         C b_r g_r\,\gamma_R b_R/\sqrt{g_R}
                                      \asymp C N_x .
$$
其它未吸收项在 $N_x$ 单位下或趋零，或多乘 $C g_R/g_r$。这是 (1)。

## 局限端路的两个响应

固定 $0<\delta_0<1/100$，令 $\nu_x$ 为两条有指定配偶的 $x\to a,x\to b$ 实际普通路径，要求均留在 $Q_{\lfloor \delta_0 R\rfloor}(x)$，用[真实同图权](../../non-gaussianity/traceaxis/active.md#普通链的绝对时间)，不除自己的质量。记 $p$ 为所余振幅，$M_L^p(x)=C_p^L(x)$ 仍计入端点振幅。取 $L=\lfloor R/4\rfloor$，$\delta_0$ 足够小。则
$$
 \boxed{\begin{aligned}
     &\limsup_R\frac{\int M_L^p(x)d\nu_x}{N_x}\le C,\\
     &\lim_R\frac{\int G_p(x,u)d\nu_x}{N_x\sqrt{g_R}}=0 .
 \end{aligned}}                                                     \tag{5}
$$
第二式中 $u$ 是任意一枚距 $x$ 为固定正倍 $R$ 的格点，与 $a,b$ 及端路限定盒保持宏观间隙。第一式由[局部前段的代价 (4)](outlet.md#三项基本比较)，把已读两路也改为正场背景，再将未读的 $x$ 至场腿接回，至多付 $C\,C^L(L_x)$。第二式则直接接回一条 $x\to u$ 路，不放大已读路径的余图；质量至多为 $C(3x-a-b-u)$。两式都允许把指定端点的有限种指派混合。

另一方面，若 $\epsilon$ 固定到使[端路局限 (1)](confine.md#真三荷的一条长路可留在只改动两端的普通图中)给出的概率下极限至少为 $1/2$，则
$$
                   \liminf_R\frac{\int M_L^p(x)d\nu_x}{N_x}
                                     \ge c_0>0 .                    \tag{6}
$$
确实，另端同样记 $\nu_y,N_y$，由[分离删边比较 (2)](../smoothing/pair.md#反向比较的方向)及分盒条件化，四条局限路和长路的同图总质量至多为
$$
        C\int M_L^p(x)d\nu_x \ \int M_L^{p'}(y)d\nu_y .
$$
原表总量由[分离单位 (1)](corridor.md#留下一条跨端连接)与 $N_x N_y$ 可比。去掉固定个数的端点指派，交换同点标签不改变质量。用 (5) 上界控制 $y$ 端即得。常数可以独立于 $\delta_0$，只须 $\epsilon$ 依 $\delta_0$ 取得足够小。

因此，只在一端局部削弱的图中，若能以一枚宏观普通体窗的响应除去普通单位 $\sqrt{g_R}$，从下方统一控制同一端到较远全正盒界的真实磁化，即可排除这里的不可见列。式 (5)–(6) 还允许只在真实两条端路的平均上作这一比较。
